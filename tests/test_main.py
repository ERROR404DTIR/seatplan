import csv,io,unittest
from main import run
class Tests(unittest.TestCase):
 def test_sample(self):
  rows=list(csv.DictReader(io.StringIO("name\nAda\nLin\nGrace\n")))
  result=run(rows)
  assert result['count']==3
if __name__=="__main__": unittest.main()
