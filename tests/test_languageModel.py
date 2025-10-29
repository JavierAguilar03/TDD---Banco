from src.languageModel import LanguageModel
def test_getlanguages_not_is_none():
    languages = LanguageModel.get_languages()
    assert languages != None
def test_getlanguages_length(): 
    languages = LanguageModel.get_languages()
    assert len(languages) > 0
def test_getlanguages_check_element_length():   
    languages = LanguageModel.get_languages()
    for lang in languages:
        assert len(lang) > 0




