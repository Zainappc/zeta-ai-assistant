"""Offline regression tests. No local model or network access required."""
import base64
import io
import json
import unittest
import zipfile
from unittest.mock import patch

import zeta


class AssistantTests(unittest.TestCase):
    def test_local_model_filter(self):
        tags = {"models": [
            {"name": "qwen3:4b-instruct"},
            {"name": "remote-cloud"},
            {"name": "remote", "remote_host": "example.org"},
        ]}
        with patch.object(zeta, "ollama", return_value=tags):
            self.assertEqual(zeta.local_models(), ["qwen3:4b-instruct"])

    def test_chat_context_window(self):
        history = [{"role": "user", "text": str(i)} for i in range(12)]
        with patch.object(zeta, "local_models", return_value=["demo"]), \
             patch.object(zeta, "ollama", return_value={"message": {"content": "Tamam"}}) as mock:
            result = zeta.dialog({"model": "demo", "history": history, "text": "Merhaba"})
        self.assertEqual(result, "Tamam")
        messages = mock.call_args.args[1]["messages"]
        self.assertEqual([m["content"] for m in messages[1:-1]], [str(n) for n in range(4, 12)])
        self.assertEqual(messages[-1]["content"], "Merhaba")

    def test_unavailable_model(self):
        with patch.object(zeta, "local_models", return_value=[]):
            with self.assertRaises(ValueError):
                zeta.dialog({"model": "missing", "text": "Test"})

    def test_search_partial_result(self):
        def fixture(url):
            if "wikipedia.org" in url:
                raise TimeoutError()
            return b"<rss><channel><item><title>Demo</title><link>https://news.google.com/rss/item</link></item></channel></rss>"
        with patch.object(zeta, "web_bytes", side_effect=fixture):
            result = zeta.search("demo")
        self.assertEqual(result["rows"][0]["title"], "Demo")
        self.assertEqual(result["failed"], ["Vikipedi"])

    def test_docx(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as doc:
            doc.writestr("word/document.xml",
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                '<w:p><w:r><w:t>Örnek CV</w:t></w:r></w:p></w:document>')
        data = base64.b64encode(buf.getvalue()).decode()
        self.assertEqual(zeta.read_resume({"ext": "docx", "data": data}), "Örnek CV")


if __name__ == "__main__":
    unittest.main()
