import urllib.request

def test_page(page):
    base_url = 'http://localhost:8000/'
    url = base_url + page
    
    try:
        response = urllib.request.urlopen(url, timeout=5)
        status = response.getcode()
        if status == 200:
            print(f"{page}: ✅ HTTP 200 OK")
            
            # 检查是否有重复的<!DOCTYPE html>
            content = response.read().decode('utf-8')
            doctype_count = content.count('<!DOCTYPE html>')
            if doctype_count == 1:
                print(f"  - 无重复HTML结构")
            else:
                print(f"  - ⚠️  发现{doctype_count}个<!DOCTYPE html>标签")
        else:
            print(f"{page}: ❌ HTTP {status} ERROR")
    except Exception as e:
        print(f"{page}: ❌ ERROR - {str(e)}")

# 测试所有页面
pages = ['index.html', 'works.html', 'journey.html', 'awards.html', 'reviews.html']
for page in pages:
    test_page(page)
