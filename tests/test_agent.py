from unittest.mock import Mock, patch
import pytest
from agent import generate_code


@patch("agent.requests.post")
def test_generate_python_code(mock_post):
    response = Mock()
    response.json.return_value = {
        "message": {"content": "```python\nprint(40)\n```"}
    }
    response.raise_for_status.return_value = None
    mock_post.return_value = response

    code = generate_code("Print 40")

    assert code == "print(40)"
    mock_post.assert_called_once()


@patch("agent.requests.post")
def test_error_is_sent_back_to_model(mock_post):
    response = Mock()
    response.json.return_value = {
        "message": {"content": "```python\nprint(40)\n```"}
    }
    response.raise_for_status.return_value = None
    mock_post.return_value = response

    generate_code("Calculate 15 + 25",
                  error="NameError: wrong_value is not defined")

    prompt = mock_post.call_args.kwargs["json"]["messages"][1]["content"]

    assert "NameError" in prompt
    assert "wrong_value" in prompt


@patch("agent.requests.post")
def test_rejects_response_without_python_block(mock_post):
    response = Mock()
    response.json.return_value = {
        "message": {"content": "Here is your answer: print(40)"}
    }
    response.raise_for_status.return_value = None
    mock_post.return_value = response

    with pytest.raises(ValueError):
        generate_code("Print 40")


@patch("agent.requests.post")
def test_ollama_connection_error(mock_post):
    import requests

    mock_post.side_effect = requests.ConnectionError("Connection failed")

    with pytest.raises(requests.ConnectionError):
        generate_code("Print 40")
