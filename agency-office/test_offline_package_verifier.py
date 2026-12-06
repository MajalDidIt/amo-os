import subprocess,sys,tempfile,time,unittest
from pathlib import Path
import verify_offline_source_package as verifier

class OfflineVerifierTests(unittest.TestCase):
 def test_existing_destination_is_never_overwritten(self):
  with tempfile.TemporaryDirectory() as directory:
   target=Path(directory);marker=target/'keep.txt';marker.write_text('preserve')
   with self.assertRaises(FileExistsError):verifier.verify(target/'absent.zip',target,sys.executable)
   self.assertEqual(marker.read_text(),'preserve')
 def test_partial_readiness_line_cannot_bypass_startup_deadline(self):
  process=subprocess.Popen([sys.executable,'-E','-s','-S','-c',"import sys,time;sys.stdout.write('partial');sys.stdout.flush();time.sleep(2)"],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  began=time.monotonic()
  try:
   with self.assertRaises(TimeoutError):verifier.startup_record(process,.15)
   self.assertLess(time.monotonic()-began,1)
  finally:
   process.terminate();process.wait(timeout=2);process.stdout.close();process.stderr.close()
 def test_complete_readiness_record_is_returned(self):
  process=subprocess.Popen([sys.executable,'-E','-s','-S','-c',"print('{\"port\":12345,\"site_packages\":false}',flush=True)"],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  try:self.assertEqual(verifier.startup_record(process,1)['port'],12345)
  finally:process.wait(timeout=2);process.stdout.close();process.stderr.close()

if __name__=='__main__':unittest.main()
