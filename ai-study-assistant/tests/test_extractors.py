from app.extractors import extract_text_from_txt

def test_txt_extractor():
    b = b"Hello world\nThis is a test"
    assert "Hello" in extract_text_from_txt(b)