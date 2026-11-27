import pytest
import json
from build_sentences import (get_seven_letter_word, parse_json_from_file, choose_sentence_structure,
                              get_pronoun, get_article, get_word, fix_agreement, build_sentence,
                              structures, pronouns, articles)

def test_get_seven_letter_word(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt="": "testing")
    assert get_seven_letter_word() == "TESTING"

def test_get_seven_letter_word_too_short(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt="": "abc")
    with pytest.raises(ValueError):
        get_seven_letter_word()

def test_parse_json_from_file():
    data = parse_json_from_file("word_lists.json")
    assert "nouns" in data
    assert "verbs" in data

def test_parse_json_from_file_not_found():
    with pytest.raises(FileNotFoundError):
        parse_json_from_file("does_not_exist.json")

def test_parse_json_from_file_bad_json(tmp_path):
    bad_file = tmp_path / "bad.json"
    bad_file.write_text("this is not json{")
    with pytest.raises(json.JSONDecodeError):
        parse_json_from_file(str(bad_file))

def test_choose_sentence_structure():
    assert choose_sentence_structure() in structures

def test_get_pronoun():
    assert get_pronoun() in pronouns

def test_get_article():
    assert get_article() in articles

def test_get_word():
    data = parse_json_from_file("word_lists.json")
    assert get_word('A', data["nouns"]) == data["nouns"][0]
    assert get_word('B', data["verbs"]) == data["verbs"][1]

def test_fix_agreement_pronoun_verb():
    sentence = ["he", "very", "run"]
    fix_agreement(sentence)
    assert sentence[2] == "runs"

def test_fix_agreement_a_to_an_vowel():
    sentence = ["a", "big", "apple"]
    fix_agreement(sentence)
    assert sentence[0] == "an"

def test_fix_agreement_a_before_consonant():
    sentence = ["a", "big", "banana"]
    fix_agreement(sentence)
    assert sentence[0] == "a"

def test_fix_agreement_the_at_start():
    sentence = ["the", "x", "y", "z", "run"]
    fix_agreement(sentence)
    assert sentence[4] == "runs"

def test_build_sentence():
    data = parse_json_from_file("word_lists.json")
    structure = ["PRO", "ADV", "VERB", "ART", "ADJ", "NOUN", "PREP", "ART", "ADJ", "NOUN"]
    result = build_sentence("ABCDEFG", structure, data)
    assert isinstance(result, str)
    assert len(result) > 0
