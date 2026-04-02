import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


class MainApiTests(unittest.TestCase):
    def test_health_endpoint(self) -> None:
        response = client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), "API working")

    @patch(
        "main.analyze_competitors",
        return_value=[
            {
                "name": "Competitor Blog 1",
                "title": "Protein Guide",
                "url": "https://example.com/protein-guide",
                "headings": ["What is protein?", "Protein benefits"],
                "content_preview": ["Protein is an essential nutrient."],
            },
            {
                "name": "Competitor Blog 2",
                "title": "Best Protein Tips",
                "url": "https://example.com/protein-tips",
                "headings": ["Best protein tips", "How to start"],
                "content_preview": ["Actionable advice for protein intake."],
            },
        ],
    )
    @patch(
        "main.retrieve_relevant_sections",
        return_value=[
            {
                "competitor": "Competitor Blog 1",
                "title": "Protein Guide",
                "url": "https://example.com/protein-guide",
                "text": "Protein supports muscle repair and satiety when used consistently.",
                "score": 0.9132,
            }
        ],
    )
    @patch("main.generate_structured_blog", return_value="# Test Blog\n\n## Tips\n\nGenerated content")
    def test_generate_endpoint(self, mock_generate_blog, mock_retrieved_sections, mock_competitors) -> None:
        response = client.get("/generate", params={"keyword": "seo content writing"})

        self.assertEqual(response.status_code, 200)
        payload = response.json()

        self.assertIn("keyword_insights", payload)
        self.assertEqual(payload["intent"], "Informational")
        self.assertEqual(len(payload["competitors"]), 2)
        self.assertIn("url", payload["competitors"][0])
        self.assertEqual(len(payload["retrieved_sections"]), 1)
        self.assertIn("gaps", payload)
        self.assertEqual(payload["blog"], "# Test Blog\n\n## Tips\n\nGenerated content")
        self.assertIn("seo_score", payload)
        self.assertIn("seo_breakdown", payload)
        self.assertIn("keyword_density", payload["seo_breakdown"])
        self.assertIn("ranking_explanation", payload)
        mock_generate_blog.assert_called_once()
        mock_retrieved_sections.assert_called_once()
        mock_competitors.assert_called_once()


if __name__ == "__main__":
    unittest.main()
