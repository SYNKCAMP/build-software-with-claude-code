from app.routing import office_for


def test_fees_go_to_accounts():
    assert office_for({"topic": "Fees"}) == "Accounts"


def test_hostel_goes_to_warden():
    assert office_for({"topic": "Hostel"}) == "Hostel warden"


def test_it_account_goes_to_it_desk():
    assert office_for({"topic": "IT account"}) == "IT desk"
