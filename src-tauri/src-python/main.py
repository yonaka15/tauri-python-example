# Tauriから呼び出し可能な関数を登録
_tauri_plugin_functions = ["test_python", "get_python_version", "run_selenium_test"]

def test_python():
    """Pythonが正常に動作しているかテスト"""
    return "Python is working! 🐍"

def get_python_version():
    """Pythonのバージョンを取得"""
    import sys
    return f"Python {sys.version}"

def run_selenium_test():
    """Seleniumとwebdriver-managerのテスト"""
    try:
        import sys
        import os
        
        # Python環境の情報を収集
        info = []
        info.append(f"Python version: {sys.version}")
        info.append(f"Current directory: {os.getcwd()}")
        
        # .venvの場所を探す（アプリバンドル内も含む）
        import sys
        
        # 実行ファイルのパスから相対パスを計算
        try:
            if hasattr(sys, '_MEIPASS'):
                base_path = sys._MEIPASS
            elif '__file__' in globals():
                base_path = os.path.dirname(os.path.abspath(__file__))
            else:
                base_path = os.getcwd()
        except:
            base_path = os.getcwd()
        
        possible_venv_locations = [
            os.path.join(os.getcwd(), '.venv'),
            os.path.join(os.path.dirname(os.getcwd()), '.venv'),
            '/Users/yonaka/workspace/tauri-python-example/.venv',
            '/Users/yonaka/workspace/tauri-python-example/src-tauri/.venv',
            os.path.join(base_path, '..', '.venv'),
            os.path.join(base_path, '..', '..', '.venv')
        ]
        
        for venv in possible_venv_locations:
            if os.path.exists(venv):
                info.append(f"Found venv at: {venv}")
                # site-packagesのパスを追加
                lib_path = os.path.join(venv, 'lib')
                if os.path.exists(lib_path):
                    python_dirs = [d for d in os.listdir(lib_path) if d.startswith('python')]
                    if python_dirs:
                        site_packages = os.path.join(lib_path, python_dirs[0], 'site-packages')
                        if os.path.exists(site_packages):
                            sys.path.insert(0, site_packages)
                            info.append(f"Added to path: {site_packages}")
                            break
        
        # Seleniumをインポート（複数の方法を試す）
        selenium_imported = False
        
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager
            selenium_imported = True
            info.append("Successfully imported Selenium!")
        except ImportError:
            # pipでインストールを試みる
            info.append("Selenium not found in venv, trying pip install...")
            try:
                import subprocess
                subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "selenium", "webdriver-manager"])
                from selenium import webdriver
                from selenium.webdriver.chrome.service import Service
                from webdriver_manager.chrome import ChromeDriverManager
                selenium_imported = True
                info.append("Successfully installed and imported Selenium!")
            except Exception as e:
                info.append(f"Failed to install Selenium: {e}")
        
        if selenium_imported:
            # ブラウザを表示モードで起動
            options = webdriver.ChromeOptions()
            # options.add_argument('--headless')  # ヘッドレスモードを無効化
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            
            # Googleにアクセス
            driver.get("https://www.google.com")
            title = driver.title
            
            # 検索ボックスを見つけて入力
            from selenium.webdriver.common.by import By
            from selenium.webdriver.common.keys import Keys
            import time
            
            try:
                # 検索ボックスを見つける
                search_box = driver.find_element(By.NAME, "q")
                
                # "Tauri Python Selenium"と入力
                search_box.send_keys("Tauri Python Selenium")
                
                # 1秒待機
                time.sleep(1)
                
                # Enterキーを押して検索
                search_box.send_keys(Keys.RETURN)
                
                # 検索結果が表示されるまで2秒待機
                time.sleep(2)
                
                # 現在のページタイトルを取得
                result_title = driver.title
                
                # さらに2秒待機して結果を確認できるようにする
                time.sleep(2)
                
                driver.quit()
                
                return f"✅ Selenium test successful!\n初期ページ: {title}\n検索後: {result_title}"
                
            except Exception as e:
                driver.quit()
                return f"✅ Page loaded but search failed: {e}\nTitle: {title}"
        else:
            return "❌ Selenium not found. Debug info:\n" + "\n".join(info)
            
    except Exception as e:
        return f"❌ Error in test function: {e}"