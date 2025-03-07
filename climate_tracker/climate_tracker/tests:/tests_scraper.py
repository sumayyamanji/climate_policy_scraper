import subprocess

def test_scrapy_crawl():
    """Test if Scrapy runs without crashing."""
    result = subprocess.run(["scrapy", "crawl", "climate_action_tracker"], capture_output=True, text=True)
    
    assert "ERROR" not in result.stderr  # Ensure no fatal errors
    assert "Finished" in result.stdout  # Check if Scrapy finishes execution

