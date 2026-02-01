import json
import urllib.request
import subprocess
import sys
import os

def get_chrome_version():
    try:
        result = subprocess.run(['google-chrome', '--version'], capture_output=True, text=True)
        version = result.stdout.strip().split()[-1]
        return version
    except Exception as e:
        print(f"Не удалось определить версию Chrome: {e}")
        sys.exit(1)

def download_chromedriver(chrome_version):
    url = "https://googlechromelabs.github.io/chrome-for-testing/known-good-versions-with-downloads.json"
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read().decode())

    # Ищем ближайшую совместимую версию
    target_prefix = chrome_version.rsplit('.', 1)[0]
    compatible = None
    for item in reversed(data['versions']):
        if item['version'].startswith(target_prefix):
            compatible = item
            break
    if not compatible:
        compatible = data['versions'][-1]

    # Ищем linux64
    for asset in compatible['downloads']['chromedriver']:
        if asset['platform'] == 'linux64':
            dl_url = asset['url']
            break
    else:
        raise Exception("ChromeDriver для linux64 не найден")

    # Скачиваем и распаковываем
    subprocess.run(['wget', '-O', '/tmp/chromedriver.zip', dl_url], check=True)
    subprocess.run(['unzip', '-o', '/tmp/chromedriver.zip', '-d', '/tmp/'], check=True)
    chromedriver_path = '/tmp/chromedriver-linux64/chromedriver'
    os.chmod(chromedriver_path, 0o755)
    os.rename(chromedriver_path, '/usr/local/bin/chromedriver')

if __name__ == "__main__":
    version = get_chrome_version()
    print(f"Установлен Chrome {version}, подбираем ChromeDriver...")
    download_chromedriver(version)
    print("ChromeDriver установлен.")