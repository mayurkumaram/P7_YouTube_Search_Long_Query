from pages.feature_page import FeaturePage

def test_p7_youtube_search_long_query(page):
    feature = FeaturePage(page)
    feature.open('https://www.youtube.com')
    feature.search('best motivational hindi songs playlist 2024')
    feature.submit_search()
    feature.wait_for_results()
    feature.screenshot('result.png')