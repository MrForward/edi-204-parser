

def test_a_wrong_se_count_is_an_error():
    with pytest.raises(EdiError):
        parse(tender_text().replace("SE*12*0001~", "SE*11*0001~"))
