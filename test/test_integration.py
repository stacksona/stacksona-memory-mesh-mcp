import json, pathlib, subprocess, sys, unittest, os, tempfile, zipfile, re, base64, urllib.parse, shutil
from scripts.build_submission import build, FILES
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
 def test_onboarding_and_public_submission(self):
  manifest=read('server.json')
  for variant in ['codex','codex-local']:
   root=ROOT/'plugins'/variant
   m=json.loads((root/'plugin.json').read_text())
   self.assertEqual(m['version'],manifest['version'])
   ext=m['extensions']['com.openai']; ui=ext['interface']
   self.assertTrue((root/ext['onboardingSkill']).is_file())
   self.assertLessEqual(len(ui['shortDescription']),30)
   self.assertLessEqual(len(ui['displayName']),30)
   for key in ['composerIcon','logo']:
    icon=(root/ui[key]).read_bytes();self.assertEqual(icon[:8],b'\x89PNG\r\n\x1a\n')
    self.assertEqual(int.from_bytes(icon[16:20],'big'),int.from_bytes(icon[20:24],'big'))
    self.assertGreaterEqual(int.from_bytes(icon[16:20],'big'),48)
   self.assertLessEqual(len(ui['defaultPrompt']),3)
   self.assertTrue(all(len(p)<=128 for p in ui['defaultPrompt']))
  public=read('plugins/codex/plugin.json')['extensions']['com.openai']
  self.assertNotIn('hooks',public)
  self.assertEqual(len(public['review']['test_cases']['positive']),5)
  self.assertEqual(len(public['review']['test_cases']['negative']),3)
  self.assertTrue(public['review']['commerce'])
  self.assertEqual(read('plugins/codex-local/plugin.json')['extensions']['com.openai']['hooks'],'./hooks/hooks.json')
  self.assertEqual(read('plugins/claude/.claude-plugin/plugin.json')['version'],manifest['version'])
 def test_brand_icon_consistency(self):
  icon=(ROOT/'plugins/codex/assets/icon.png').read_bytes()
  self.assertEqual(icon[:8],b'\x89PNG\r\n\x1a\n')
  self.assertEqual(int.from_bytes(icon[16:20],'big'),512)
  self.assertEqual(int.from_bytes(icon[20:24],'big'),512)
  for variant in ['claude','codex-local']:
   self.assertEqual((ROOT/'plugins'/variant/'assets/icon.png').read_bytes(),icon)
  claude=read('plugins/claude/.claude-plugin/plugin.json')
  self.assertEqual(claude['icon'],'./assets/icon.png')
  self.assertEqual(read('server.json')['icons'],[{'src':'https://raw.githubusercontent.com/stacksona/stacksona-memory-mesh-mcp/main/plugins/codex/assets/icon.png','mimeType':'image/png','sizes':['512x512']}])
 def test_submission_package(self):
  with tempfile.TemporaryDirectory() as directory:
   temp=pathlib.Path(directory)
   one=temp/'one.zip'; two=temp/'two.zip'
   build(one); build(two)
   self.assertEqual(one.read_bytes(),two.read_bytes())
   with zipfile.ZipFile(one) as z:
    self.assertEqual(set(z.namelist()),set(FILES))
    self.assertEqual(json.loads(z.read('mcp.json'))['mcpServers']['stacksona-memory']['url'],URL)
    self.assertIsNone(z.testzip())
   copy=temp/'copy'; shutil.copytree(ROOT/'plugins/codex',copy)
   (copy/'.env').write_text('synthetic-secret')
   with self.assertRaises(ValueError): build(temp/'bad.zip',copy)
   (copy/'.env').unlink()
   (copy/'plugin.json').unlink()
   (copy/'plugin.json').symlink_to(ROOT/'plugins/codex/plugin.json')
   with self.assertRaises(ValueError): build(temp/'bad.zip',copy)
 def test_native_install_links(self):
  text=(ROOT/'README.md').read_text()
  cursor=re.search(r'https://cursor\.com/install-mcp\?[^)]+',text).group()
  params=urllib.parse.parse_qs(urllib.parse.urlsplit(cursor).query)
  self.assertEqual(params['name'],['stacksona-memory'])
  self.assertEqual(json.loads(base64.b64decode(params['config'][0])),{'url':URL})
  vscode=re.search(r'vscode:mcp/install\?([^)]*)',text).group(1)
  self.assertEqual(json.loads(urllib.parse.unquote(vscode)),{'name':'stacksona-memory','type':'http','url':URL})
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
