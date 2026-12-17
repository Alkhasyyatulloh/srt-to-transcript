import unittest
from srt_to_transcript import to_transcript
S="1\n00:01:05,000 --> 00:01:07,000\n<i>Hello</i> world\n"
class T(unittest.TestCase):
    def test_plain(self): self.assertEqual(to_transcript(S),"Hello world\n")
    def test_timestamps(self): self.assertIn("[01:05] Hello world",to_transcript(S,True))
if __name__=="__main__": unittest.main()
