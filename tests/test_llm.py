from types import SimpleNamespace

from models.llm import extract_text


def test_extract_text_skips_thinking():
    response = SimpleNamespace(
        message=SimpleNamespace(
            content=[
                SimpleNamespace(
                    type="thinking",
                    thinking="internal reasoning",
                ),
                SimpleNamespace(
                    type="text",
                    text='{"result": "success"}',
                ),
            ]
        )
    )

    result = extract_text(response)

    assert result == '{"result": "success"}'