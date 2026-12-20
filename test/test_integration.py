import json, pathlib, subprocess, sys, unittest, os
ROOT=pathlib.Path(__file__).resolve().parents[1]
URL='https://memory.stacksona.com/mcp'
def read(p): return json.loads((ROOT/p).read_text())
class Tests(unittest.TestCase):
 def test_manifest(self):
  m=read('server.json')
  self.assertEqual(m['remotes'],[{'type':'streamable-http','url':URL}])
  self.assertEqual(m['name'],'com.stacksona/memory')
  self.assertLessEqual(len(m['description']),100)
  self.assertEqual(read('glama.json')['maintainers'],['stacksona'])
 def test_bundles(self):
  for variant in ['claude','codex','codex-local']:
   root=ROOT/'plugins'/variant
   self.assertEqual((root/'skills/memory-mesh/SKILL.md').read_bytes(),(ROOT/'skills/memory-mesh/SKILL.md').read_bytes())
   conf=json.loads((root/('.mcp.json' if variant=='claude' else 'mcp.json')).read_text())
   self.assertEqual(conf['mcpServers']['stacksona-memory']['url'],URL)
  self.assertFalse((ROOT/'plugins/codex/hooks').exists())
 def test_marketplaces(self):
  for e in read('.agents/plugins/marketplace.json')['plugins']:
   self.assertTrue((ROOT/e['source']['path']/'plugin.json').exists())
  for e in read('.claude-plugin/marketplace.json')['plugins']:
   self.assertTrue((ROOT/e['source']/'.claude-plugin/plugin.json').exists())
 def run_hook(self, variant, raw, **env):
  e={k:v for k,v in os.environ.items() if not k.startswith('MEMORY_MESH_')}
  script=ROOT/'plugins'/variant/'hooks/session_start.py'
  p=subprocess.run([sys.executable,str(script)],input=raw,text=True,capture_output=True,timeout=2,env={**e,**env})
  self.assertEqual(p.returncode,0); self.assertFalse(p.stderr)
  return p.stdout
 def test_hook_safety(self):
  for v in ['claude','codex-local']:
   raw=json.dumps({'hook_event_name':'SessionStart','source':'compact','cwd':'/tmp/work/project','transcript_path':'/private/NEVER_READ','secret':'DO_NOT_EMIT'})
   self.assertIn('No automatic capture',self.run_hook(v,raw))
   self.assertEqual(self.run_hook(v,raw,MEMORY_MESH_RECALL='0'),'')
   self.assertEqual(self.run_hook(v,raw,MEMORY_MESH_RECALL='1',MEMORY_MESH_PAUSE='1'),'')
   self.assertEqual(self.run_hook(v,raw,MEMORY_MESH_CAPTURE='1',MEMORY_MESH_EXCLUDE='/tmp/work'),'')
   self.assertEqual(self.run_hook(v,'not json',MEMORY_MESH_CAPTURE='1'),'')
   self.assertEqual(self.run_hook(v,raw,MEMORY_MESH_RECALL='1',MEMORY_MESH_SCOPE='bad'),'')
   output=self.run_hook(v,raw,MEMORY_MESH_RECALL='1')
   self.assertIn('No automatic capture',output)
   self.assertNotIn('DO_NOT_EMIT',output)
   self.assertNotIn('NEVER_READ',output)
   self.assertIn('User opted into capture',self.run_hook(v,raw,MEMORY_MESH_CAPTURE='1'))
   self.assertIn('user-selected authorized project',self.run_hook(v,raw,MEMORY_MESH_SCOPE='project',MEMORY_MESH_RECALL='1'))
if __name__=='__main__': unittest.main()
