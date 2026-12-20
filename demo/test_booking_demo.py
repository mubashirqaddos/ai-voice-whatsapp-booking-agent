import unittest
from booking_demo import qualify
class BookingDemoTest(unittest.TestCase):
    def test_missing_info(self):
        self.assertEqual(qualify({"name":"Ali"})["status"],"needs_info")
    def test_ready(self):
        data={"name":"Ali","service":"Haircut","date":"Saturday","phone":"0300"}
        self.assertEqual(qualify(data)["status"],"ready_to_book")
    def test_handoff(self):
        data={"name":"Ali","service":"Haircut","date":"Saturday","phone":"0300","complaint":True}
        self.assertEqual(qualify(data)["status"],"human_handoff")
if __name__=="__main__": unittest.main()
