import subprocess

def test_scrapy_crawl():
    """Test if Scrapy runs without crashing."""
    result = subprocess.run(["scrapy", "crawl", "climate_action_tracker", "--nolog"], capture_output=True, text=True)
    
    print("STDOUT:", result.stdout)  # Debugging: Print Scrapy output
    print("STDERR:", result.stderr)

    assert result.returncode == 0  # Ensure Scrapy runs without crashing
    assert any(phrase in result.stderr for phrase in ["Spider closed", "Closing spider", "Crawled", "Finished"])  
