import json
from flask import Flask, request, render_template, jsonify, send_file
import time
import requests
from datetime import datetime, timedelta
from io import BytesIO
import os
from urllib.parse import urlparse
import random
import re
import uuid
import string

app = Flask(__name__)

# Token dosyasını güvenli bir yerden yükleyin, doğrudan kodda saklamayın
# Varsayılan: proje kökündeki token.json
TOKEN_FILE_PATH = os.path.join(os.path.dirname(__file__), 'token.json')
PROXY_FILE_PATH = os.path.join(os.path.dirname(__file__), 'proxy.json')

def load_token_data():
    try:
        with open(TOKEN_FILE_PATH, 'r') as dosya:
            return json.load(dosya)
    except FileNotFoundError:
        print(f"Hata: Token dosyası bulunamadı: {TOKEN_FILE_PATH}")
        return {}
    except json.JSONDecodeError:
        print(f"Hata: Token dosyası geçersiz JSON formatında: {TOKEN_FILE_PATH}")
        return {}

token_data = load_token_data()
token = token_data.get('token')
android_idim = token_data.get('android_id_yeni')
usero = token_data.get('user_agent')

def load_proxy_config():
    try:
        with open(PROXY_FILE_PATH, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"enabled": False}
    except json.JSONDecodeError:
        return {"enabled": False}

def save_proxy_config(cfg: dict):
    with open(PROXY_FILE_PATH, 'w') as f:
        json.dump(cfg, f)

def get_proxies():
    cfg = load_proxy_config()
    if not isinstance(cfg, dict) or not cfg.get('enabled'):
        return None
    scheme = (cfg.get('scheme') or 'http').lower()
    host = (cfg.get('host') or '').strip()
    port = str(cfg.get('port') or '').strip()
    username = (cfg.get('username') or '').strip()
    password = (cfg.get('password') or '').strip()
    if not host or not port:
        return None
    auth = ''
    if username:
        auth = f"{username}:{password}@"
    proxy_url = f"{scheme}://{auth}{host}:{port}"
    return {"http": proxy_url, "https": proxy_url}

def generate_nav_chain() -> str:
    """Gerçek kullanıcı davranışını taklit eden, güncel zaman tabanlı nav-chain üretir."""
    base_time = time.time() - random.uniform(30.0, 180.0)
    t1 = base_time
    t2 = t1 + random.uniform(3.0, 20.0)
    t3 = t2 + random.uniform(0.2, 2.0)
    t4 = t3 + random.uniform(0.1, 1.2)
    t5 = t4 + random.uniform(0.2, 1.5)
    t6 = t5 + random.uniform(0.1, 0.8)
    # Adım numaralarını her seferinde farklı ama artan şekilde üret
    start_idx = random.randint(1, 5)
    idx2 = start_idx + random.randint(1, 4)
    idx3 = idx2 + random.randint(1, 4)
    idx4 = idx3 + random.randint(1, 3)
    idx5 = idx4 + random.randint(1, 3)
    idx6 = idx5 + random.randint(1, 3)

    cold_or_warm = 'cold_start' if random.random() < 0.4 else 'warm_start'

    return (
        f"MainFeedFragment:feed_timeline:{start_idx}:{cold_or_warm}:{t1:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx2}:on_launch_direct_inbox:{t2:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx3}:button:{t3:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx4}:button:{t4:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx5}:button:{t5:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx6}:button:{t6:.3f}::"
    )





def android_id() -> str:
    id_length = 16
    characters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(characters) for _ in range(id_length))


def giris_yap(username: str, password: str):
    android_id_yeni = android_id()
    current_timestamp = time.time()

    user_agent_path = os.path.join(os.path.dirname(__file__), 'user_agent.json')
    with open(user_agent_path, 'r') as file:
        user_agents = json.load(file)

    selected_user_agent = random.choice(user_agents)

    nav_chain = (
        f'SelfFragment:self_profile:2:main_profile:{current_timestamp:.3f}::,'
        f'ProfileMediaTabFragment:self_profile:3:button:{current_timestamp+random.uniform(0.2,0.6):.3f}::,'
        f'SettingsScreenFragment:ig_settings:4:button:{current_timestamp+random.uniform(1.5,3.0):.3f}::,'
        f'com.bloks.www.caa.login.aymh_single_profile_screen_entry:com.bloks.www.caa.login.aymh_single_profile_screen_entry:6:button:{current_timestamp+random.uniform(0.2,0.6):.3f}::'
    )
    random_uuid = uuid.uuid4()
    random_uuid_str = str(random_uuid)
    headers_login = {
        'x-ig-app-locale': 'tr_TR',
        'x-ig-device-locale': 'tr_TR',
        'x-ig-mapped-locale': 'tr_TR',
        'x-bloks-is-prism-enabled': 'true',
        'x-bloks-prism-button-version': 'PROPOSAL_A',
        'x-bloks-prism-colors-enabled': 'false',
        'x-bloks-prism-font-enabled': 'false',
        'x-ig-attest-params': '{"attestation":[{"version":2,"type":"keystore","errors":[],"challenge_nonce":"","signed_nonce":"","key_hash":""}]}',
        'x-bloks-is-layout-rtl': 'false',
        'x-ig-device-id': random_uuid_str,
        'x-ig-android-id': f'android-{android_id_yeni}',
        'x-ig-timezone-offset': '10800',
        'x-ig-nav-chain': nav_chain,
        'x-fb-connection-type': 'WIFI',
        'x-ig-connection-type': 'WIFI',
        'x-ig-capabilities': '3brTv10=',
        'x-ig-app-id': '567067343352427',
        'priority': 'u=3',
        'user-agent': f'{selected_user_agent}',
        'accept-language': 'tr-TR, en-US',
        'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'x-fb-http-engine': 'Liger',
        'x-fb-client-ip': 'True',
        'x-fb-server-cluster': 'True',
    }
    data = {
        'params': (
            '{"client_input_params":{'
            '"should_show_nested_nta_from_aymh":1,'
            '"device_id":"android-' + android_id_yeni + '",'
            '"login_attempt_count":1,'
            '"secure_family_device_id":"",'
            '"machine_id":"' + android_id_yeni + '",'
            '"accounts_list":[{'
            '"uid":"",'
            '"credential_type":"none",'
            '"token":""},'
            '{"credential_type":"google_oauth",'
            '"account_type":"google_oauth",'
            '"token":""}],'
            '"auth_secure_device_id":"",'
            '"has_whatsapp_installed":1,'
            '"password":"#PWD_INSTAGRAM:0:0:' + password + '",'
            '"sso_token_map_json_string":"{\\"62428590454\\":[]}",'
            '"family_device_id":"' + random_uuid_str + '",'
            '"fb_ig_device_id":[],'
            '"device_emails":[""],'
            '"try_num":1,'
            '"lois_settings":{"lois_token":"","lara_override":""},'
            '"event_flow":"login_manual",'
            '"event_step":"home_page",'
            '"headers_infra_flow_id":"",'
            '"openid_tokens":{"":""},'
            '"client_known_key_hash":"",'
            '"contact_point":"' + username + '",'
            '"encrypted_msisdn":""},'
            '"server_params":{'
            '"should_trigger_override_login_2fa_action":0,'
            '"is_from_logged_out":1,'
            '"should_trigger_override_login_success_action":0,'
            '"login_credential_type":"none",'
            '"server_login_source":"login",'
            '"waterfall_id":"' + random_uuid_str + '",'
            '"login_source":"Login",'
            '"is_platform_login":0,'
            '"INTERNAL__latency_qpl_marker_id":36707139,'
            '"offline_experiment_group":"caa_iteration_v3_perf_ig_4",'
            '"is_from_landing_page":0,'
            '"password_text_input_id":"9xrg1k:86",'
            '"is_from_empty_password":0,'
            '"ar_event_source":"login_home_page",'
            '"qe_device_id":"'+random_uuid_str+'",'
            '"username_text_input_id":"9xrg1k:85",'
            '"layered_homepage_experiment_group":null,'
            '"device_id":"android-'+android_id_yeni+'",'
            '"INTERNAL__latency_qpl_instance_id":6.0090341600153E13,'
            '"reg_flow_source":"aymh_single_profile_native_integration_point",'
            '"is_caa_perf_enabled":1,'
            '"credential_type":"password",'
            '"caller":"gslr",'
            '"family_device_id":null, '
            '"INTERNAL_INFRA_THEME":"harm_f",'
            '"access_flow_version":"F2_FLOW",'
            '"is_from_logged_in_switcher":0}}'
        ),
        'bk_client_context': (
            '{"bloks_version":"af73ae8cc48182fdcaf2eb0beac7935cb25fd05d18118022cd3f433a4b04e459",'
            '"styles_id":"instagram"}'
        ),
        'bloks_versioning_id': 'af73ae8cc48182fdcaf2eb0beac7935cb25fd05d18118022cd3f433a4b04e459',
    }

    try:
        response = requests.post(
            'https://i.instagram.com/api/v1/bloks/apps/com.bloks.www.bloks.caa.login.async.send_login_request/',
            headers=headers_login,
            data=data,
            timeout=15,
            proxies=get_proxies(),
        )
        response.raise_for_status()
    except requests.RequestException as e:
        raise RuntimeError(f'Login isteği başarısız: {e}')

    yeni = response.json()

    def find_bearer_token(data_obj):
        # Hem 'Bearer IGT:' hem de sadece 'IGT:' formatını yakala
        token_pattern = re.compile(r'(?:Bearer\s+)?IGT:[A-Za-z0-9:_\-]+')
        if isinstance(data_obj, dict):
            for key, value in data_obj.items():
                if isinstance(value, str):
                    match = token_pattern.search(value)
                    if match:
                        token_value = match.group(0)
                        return token_value if token_value.startswith('Bearer') else f'Bearer {token_value}'
                elif isinstance(value, (dict, list)):
                    result = find_bearer_token(value)
                    if result:
                        return result
        elif isinstance(data_obj, list):
            for item in data_obj:
                result = find_bearer_token(item)
                if result:
                    return result
        return None

    # Özel hata durumlarını kontrol et
    if isinstance(yeni, dict):
        if yeni.get('two_factor_required'):
            raise RuntimeError('İki aşamalı doğrulama gerekli (2FA). Uygulamada doğrulayın ve tekrar deneyin.')
        if yeni.get('challenge') or yeni.get('challenge_required'):
            raise RuntimeError('Challenge gerekli. Hesabınızda güvenlik doğrulaması gerekiyor.')
        if yeni.get('error_type') == 'rate_limit_error':
            raise RuntimeError('Hız limiti aşıldı. Bir süre bekleyip tekrar deneyin.')

    bearer_token = find_bearer_token(yeni)

    if not bearer_token:
        raise RuntimeError('Bearer token bulunamadı. Challenge/2FA veya format değişikliği olabilir.')

    token_path = os.path.join(os.path.dirname(__file__), 'token.json')
    with open(token_path, 'w') as f:
        json.dump({"token": bearer_token, "android_id_yeni": android_id_yeni, "user_agent": selected_user_agent}, f)

    return bearer_token, android_id_yeni, selected_user_agent


def profili_sorgula(user_id: str, token_value: str, user_agent: str):
    headers_profile = {
        'x-fb-friendly-name': 'ProfileUserInfo',
        'x-ig-capabilities': '3brTv10=',
        'authorization': token_value,
        'content-type': 'application/x-www-form-urlencoded',
        'x-root-field-name': 'xdt_users__info',
        'accept-language': 'tr-TR, en-US',
        'x-fb-request-analytics-tags': '{"network_tags":{"product":"567067343352427","purpose":"none","request_category":"graphql","retry_attempt":"0"},"application_tags":"pando"}',
        'x-ig-app-id': '567067343352427',
        'x-graphql-client-library': 'pando',
        'x-fb-rmd': 'fail=Server:NoUrlMap,Default:INVALID_MAP;v=;ip=;tkn=;reqTime=0;recvTime=0',
        'x-tigon-is-retry': 'False',
        'user-agent': user_agent,
        'x-fb-http-engine': 'Liger',
        'x-fb-client-ip': 'True',
        'x-fb-server-cluster': 'True',
    }

    data_profile = {
        'method': 'post',
        'pretty': 'false',
        'format': 'json',
        'server_timestamps': 'true',
        'locale': 'user',
        'fb_api_req_friendly_name': 'ProfileUserInfo',
        'client_doc_id': '201960159614828159292946682190',
        'enable_canonical_naming': 'true',
        'enable_canonical_variable_overrides': 'true',
        'enable_canonical_naming_ambiguous_type_prefixing': 'true',
        'variables': '{"use_defer":true,"user_id":"'+user_id+'","from_module":"direct_thread","entry_point":"profile"}',
    }

    try:
        response = requests.post(
            'https://i.instagram.com/graphql/query',
            headers=headers_profile,
            data=data_profile,
            timeout=10,
            proxies=get_proxies(),
        )
        response.raise_for_status()
        try:
            response_data = json.loads(response.text.split("\n", 1)[0])
        except json.JSONDecodeError:
            print(f"JSONDecodeError: Yanıt ayrıştırılamadı (User ID: {user_id})")
            return None
    except requests.exceptions.RequestException as e:
        print(f"İstek Hatası (User ID: {user_id}): {e}")
        return None

    def extract_user_info(data_obj):
        try:
            user_info = data_obj['data']['1$xdt_users__info(entry_point:$entry_point,from_module:$from_module,user_id:$user_id)']['user']
            return {
                'username': user_info.get('username', ''),
                'profile_pic_url': user_info.get('profile_pic_url', '')
            }
        except KeyError as e:
            print(f"KeyError (User ID: {user_id}): {e}")
            return None

    return extract_user_info(response_data)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_data', methods=['POST'])
def get_data():
    try:
        # Giriş kontrolü: token/UA/cihaz bilgisi yoksa önce giriş istenir
        if not token or not usero or not android_idim:
            return jsonify({"error": "Oturum bilgisi yok. Lütfen önce giriş yapın."}), 401
        date_str = request.form['date']
        time_str = request.form['time']
        maxo_raw = request.form['max']
        try:
            maxo_int = max(1, min(50, int(maxo_raw)))
        except Exception:
            maxo_int = 20
        datetime_str = f"{date_str} {time_str}"
        datetime_obj = datetime.strptime(datetime_str, '%Y-%m-%d %H:%M')

        group = request.form['group']
        
        # Artık group değeri direkt thread ID olarak geliyor
        grup_id = group
        if not grup_id:
            return jsonify({"error": "Grup seçimi yapılmadı"}), 400
        
        # Thread ID formatını kontrol et
        if not grup_id.isdigit() or len(grup_id) < 10:
            return jsonify({"error": "Geçersiz thread ID formatı"}), 400

        timestamp_start = int(time.mktime((datetime_obj - timedelta(hours=3)).timetuple()) * 1_000_000)
        timestamp_end = int(time.mktime((datetime_obj + timedelta(days=1) - timedelta(hours=3)).timetuple()) * 1_000_000)

        params = {
            'min_timestamp': str(timestamp_start),
            'max_timestamp': str(timestamp_end),
            'limit': str(maxo_int),
            'media_type': 'media_shares',
        }

        # Basit backoff ile IG isteklerini daha nazik yap
        backoff_delays = [0.0, 0.5, 1.2]
        last_exception = None
        response = None
        for delay in backoff_delays:
            if delay:
                time.sleep(delay + random.uniform(0.05, 0.2))
            try:
                response = requests.get(
            f'https://i.instagram.com/api/v1/direct_v2/threads/{grup_id}/media/',
            params=params,
            headers=generate_headers(token, android_idim, usero),
                    timeout=10,
                    proxies=get_proxies(),
                )
                response.raise_for_status()
                break
            except requests.RequestException as e:
                last_exception = e
                continue
        if last_exception and (response is None or not getattr(response, 'ok', False)):
            raise last_exception

        json_data = response.json()
        results = []
        hatali_kullanicilar = []
        seen_user_ids = set()

        for item in json_data.get('items', []):
            timestamp = item.get('timestamp')
            caption = item.get('media', {}).get('caption', {})
            username = caption.get('user', {}).get('username') if caption else None
            profile_picture = caption.get('user', {}).get('profile_pic_url') if caption else None
            short_code = item.get('media', {}).get('code')
            user_id_ = item.get('sender_id')
            original_user_id = caption.get('user', {}).get('pk') if caption else None

            timestamp = timestamp or "empty"
            username = username or "empty"
            profile_picture = profile_picture or "empty"
            short_code = short_code or "empty"
            user_id_ = user_id_ or "empty"
            original_user_id = original_user_id or "empty"

            timestamp_seconds = int(timestamp) / 1_000_000
            item_date = datetime.fromtimestamp(timestamp_seconds)
            item_date_tr = item_date + timedelta(hours=3)

            if user_id_ == original_user_id:
                if item_date_tr.date() == datetime_obj.date():
                    results.append({
                        'timestamp': timestamp,
                        'username': str(username),
                        'profile_picture': str(profile_picture),
                        'short_code': short_code,
                        'item_date': item_date_tr
                    })
            else:
                kulln = str(user_id_)
                if kulln in seen_user_ids:
                    continue
                seen_user_ids.add(kulln)
                try:
                    # Profil sorgusunu aynı UA ile yap, istekleri hafif geciktir
                    time.sleep(random.uniform(0.15, 0.35))
                    user_info = profili_sorgula(kulln, token, usero)
                    if user_info and isinstance(user_info, dict):
                        kullanici_adi = user_info.get('username')
                        profil_resmi = user_info.get('profile_pic_url')
                        if kullanici_adi and profil_resmi:
                            if item_date_tr.date() == datetime_obj.date():
                                results.append({
                                    'timestamp': timestamp,
                                    'username': kullanici_adi,
                                    'profile_picture': profil_resmi,
                                    'short_code': short_code,
                                    'item_date': item_date_tr
                                })
                        else:
                            hatali_kullanicilar.append(kulln)
                            print(f"Bilgileri alınamayan kullanıcı (eksik veri): {kulln}")
                    else:
                        hatali_kullanicilar.append(kulln)
                        print(f"Profil bilgisi alınamadı (None döndü): {kulln}")
                except Exception as e:
                    hatali_kullanicilar.append(kulln)
                    print(f"Profil sorgulama hatası ({kulln}): {e}")

        if hatali_kullanicilar:
            print(f"Hatalı kullanıcılar: {hatali_kullanicilar}")
        # Datetime nesneleri JSON'a uygun hale getirilsin
        results_json = [
            {
                'timestamp': r['timestamp'],
                'username': r['username'],
                'profile_picture': r['profile_picture'],
                'short_code': r['short_code'],
                'item_date_str': r['item_date'].strftime('%Y-%m-%d %H:%M:%S')
            }
            for r in results
        ]
        return jsonify({"results": results_json, "date_str": datetime_str})

    except requests.RequestException as e:
        return jsonify({"error": "API isteği başarısız", "details": str(e)})
    except Exception as e:
        return jsonify({"error": "Beklenmeyen bir hata oluştu", "details": str(e)})

@app.route('/get_groups')
def get_groups():
    """Grup listesini getirir - önce JSON'dan, yoksa Instagram'dan"""
    try:
        # Giriş kontrolü
        if not token or not usero or not android_idim:
            return jsonify({"error": "Oturum bilgisi yok. Lütfen önce giriş yapın."}), 401
        
        # Önce groups.json'dan yüklemeye çalış
        groups = load_groups_from_json()
        
        # Eğer JSON'dan yüklenemezse, Instagram'dan çek
        if groups is None:
            print("📡 Instagram'dan yeni grup listesi alınıyor...")
            threads = get_inbox_groups(token, android_idim, usero)
            
            if not threads:
                return jsonify({"error": "Instagram'dan grup listesi alınamadı"}), 500
            
            # Sadece grup thread'lerini filtrele
            groups = []
            for thread in threads:
                if thread.get('is_group', False):
                    groups.append({
                        'thread_id': thread.get('thread_id'),
                        'thread_title': thread.get('thread_title', 'İsimsiz Grup'),
                        'users_count': len(thread.get('users', []))
                    })
            
            # Yeni listeyi JSON'a kaydet
            save_groups_to_json(groups)
        
        return jsonify({
            "success": True,
            "groups": groups,
            "total_count": len(groups),
            "source": "json" if groups else "instagram"
        })
        
    except Exception as e:
        return jsonify({"error": f"Grup listesi alınamadı: {str(e)}"}), 500

@app.route('/refresh_groups', methods=['POST'])
def refresh_groups():
    """Instagram'dan grup listesini manuel olarak yeniler"""
    try:
        # Giriş kontrolü
        if not token or not usero or not android_idim:
            return jsonify({"error": "Oturum bilgisi yok. Lütfen önce giriş yapın."}), 401
        
        # Instagram'dan yeni grup listesi al
        new_groups = refresh_groups_from_instagram()
        
        if new_groups is None:
            return jsonify({"error": "Grup listesi yenilenemedi"}), 500
        
        return jsonify({
            "success": True,
            "message": f"{len(new_groups)} grup başarıyla yenilendi!",
            "groups": new_groups,
            "total_count": len(new_groups)
        })
        
    except Exception as e:
        return jsonify({"error": f"Grup yenileme hatası: {str(e)}"}), 500

@app.route('/profile_picture')
def profile_picture():
    url = request.args.get('url')
    try:
        # Basit SSRF koruması: yalnızca http/https ve bilinen IG/CDN alan adlarına izin ver
        if not url:
            return jsonify({"error": "Geçersiz istek"}), 400
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return jsonify({"error": "Geçersiz şema"}), 400
        allowed_suffixes = (".instagram.com", ".cdninstagram.com", ".fbcdn.net")
        host_lc = (parsed.netloc or "").lower()
        # Net eşleşme veya alt alan adları için sonek kontrolü
        if not (host_lc.endswith("instagram.com") or any(host_lc.endswith(suf) for suf in allowed_suffixes)):
            return jsonify({"error": "Bu hosta izin verilmiyor"}), 400
        response = requests.get(url, timeout=8, proxies=get_proxies())
        response.raise_for_status()
        return send_file(BytesIO(response.content), mimetype='image/jpeg')
    except requests.RequestException as e:
        return jsonify({"error": "Resim isteği başarısız", "details": str(e)})

# Tek şablon: index.html kullanılıyor

@app.route('/giris_yaps', methods=['POST'])
def giris():
    if request.method == 'POST':
        try:
            kullanici_adi = request.form['kullanici_adi']
            sifre = request.form['sifre']
            token_degeri, androidid, user_agent = giris_yap(kullanici_adi, sifre)

            # Token bilgilerini güncelle ve kaydet
            new_token_data = {"token": token_degeri, "android_id_yeni": androidid, "user_agent": user_agent}
            with open(TOKEN_FILE_PATH, 'w') as dosya:
                json.dump(new_token_data, dosya)

            # Mevcut oturumu yeniden yükle
            global token, android_idim, usero
            token_data = load_token_data()
            token = token_data.get('token')
            android_idim = token_data.get('android_id_yeni')
            usero = token_data.get('user_agent')

            # Güvenlik: istemciye gizli bilgileri döndürmeyin
            return jsonify({"ok": True, "message": "Giriş başarılı ve token güncellendi!"})
        except RuntimeError as e:
            return jsonify({"ok": False, "error": str(e)}), 400
        except Exception as e:
            return jsonify({"ok": False, "error": f"Beklenmeyen hata: {e}"}), 500


@app.route('/set_proxy', methods=['POST'])
def set_proxy():
    try:
        enabled = request.form.get('enabled', 'false').lower() in ('1', 'true', 'yes', 'on')
        scheme = (request.form.get('scheme') or 'http').lower()
        host = (request.form.get('host') or '').strip()
        port = request.form.get('port')
        username = (request.form.get('username') or '').strip()
        password = (request.form.get('password') or '').strip()
        if enabled:
            if scheme not in ('http', 'https', 'socks5'):
                return jsonify({"ok": False, "error": "Geçersiz proxy türü"}), 400
            try:
                port = int(port)
            except Exception:
                return jsonify({"ok": False, "error": "Geçersiz port"}), 400
            if not host or not port:
                return jsonify({"ok": False, "error": "Host ve port zorunlu"}), 400
        cfg = {
            "enabled": enabled,
            "scheme": scheme,
            "host": host,
            "port": port,
            "username": username,
            "password": password,
        }
        save_proxy_config(cfg)
        return jsonify({"ok": True})
    except Exception as e:
        return jsonify({"ok": False, "error": f"Hata: {e}"}), 500


@app.route('/current_proxy', methods=['GET'])
def current_proxy():
    cfg = load_proxy_config()
    # Parolayı döndürmeyelim
    if 'password' in cfg:
        cfg['password'] = '***' if cfg.get('password') else ''
    return jsonify(cfg)

# Instagram grup yönetimi fonksiyonları (thread_id.py'den taşındı)
def generate_nav_chain():
    """Gerçek kullanıcı davranışını taklit eden dinamik nav-chain üretir"""
    base_time = time.time() - random.uniform(30.0, 180.0)
    t1 = base_time
    t2 = t1 + random.uniform(3.0, 20.0)
    t3 = t2 + random.uniform(0.2, 2.0)
    t4 = t3 + random.uniform(0.1, 1.2)
    t5 = t4 + random.uniform(0.2, 1.5)
    t6 = t5 + random.uniform(0.1, 0.8)
    
    # Adım numaralarını her seferinde farklı ama artan şekilde üret
    start_idx = random.randint(1, 5)
    idx2 = start_idx + random.randint(1, 4)
    idx3 = idx2 + random.randint(1, 4)
    idx4 = idx3 + random.randint(1, 3)
    idx5 = idx4 + random.randint(1, 3)
    idx6 = idx5 + random.randint(1, 3)

    cold_or_warm = 'cold_start' if random.random() < 0.4 else 'warm_start'

    return (
        f"MainFeedFragment:feed_timeline:{start_idx}:{cold_or_warm}:{t1:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx2}:on_launch_direct_inbox:{t2:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx3}:button:{t3:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx4}:button:{t4:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx5}:button:{t5:.3f}::,"
        f"DirectInboxFragment:direct_inbox:{idx6}:button:{t6:.3f}::"
    )

def generate_headers(token, android_id, user_agent):
    """Her istek için dinamik header üretir (bot tespitini önler)"""
    return {
        'x-ig-app-locale': 'tr_TR',
        'x-ig-device-locale': 'tr_TR',
        'x-ig-mapped-locale': 'tr_TR',
        'x-ig-android-id': f'android-{android_id}',
        'x-ig-timezone-offset': '10800',
        'x-ig-nav-chain': generate_nav_chain(),
        'x-fb-connection-type': 'WIFI',
        'x-ig-connection-type': 'WIFI',
        'x-ig-capabilities': '3brTv10=',
        'x-ig-app-id': '567067343352427',
        'priority': 'u=3',
        'user-agent': user_agent,
        'accept-language': 'tr-TR, en-US',
        'authorization': token,
        'x-fb-http-engine': 'Liger',
        'x-fb-client-ip': 'True',
        'x-fb-server-cluster': 'True',
    }

def get_inbox_groups(token, android_id, user_agent):
    """Instagram inbox'taki tüm grupları getirir"""
    url = 'https://i.instagram.com/api/v1/direct_v2/inbox/'
    
    params = {
        'visual_message_return_type': 'unseen',
        'eb_device_id': '0',
        'folder': '1',
        'igd_request_log_tracking_id': str(uuid.uuid4()),
        'no_pending_badge': 'true',
        'thread_message_limit': '5',
        'persistentBadging': 'true',
        'limit': '50',  # Daha fazla grup almak için
        'is_prefetching': 'false',
        'fetch_reason': 'manual_refresh'
    }
    
    headers = generate_headers(token, android_id, user_agent)
    
    try:
        print("🔄 Instagram'dan grup listesi alınıyor...")
        response = requests.get(url, params=params, headers=headers, timeout=15)
        response.raise_for_status()
        
        data = response.json()
        return data.get('inbox', {}).get('threads', [])
        
    except requests.RequestException as e:
        print(f"❌ API isteği başarısız: {e}")
        return []
    except json.JSONDecodeError as e:
        print(f"❌ JSON ayrıştırma hatası: {e}")
        return []

def load_groups_from_json():
    """groups.json dosyasından grup listesini yükler"""
    try:
        with open('groups.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("⚠️ groups.json dosyası bulunamadı. Instagram'dan yeni grup listesi alınıyor...")
        return None
    except json.JSONDecodeError:
        print("⚠️ groups.json dosyası bozuk. Instagram'dan yeni grup listesi alınıyor...")
        return None

def save_groups_to_json(groups_data):
    """Grup listesini groups.json dosyasına kaydeder"""
    try:
        with open('groups.json', 'w', encoding='utf-8') as f:
            json.dump(groups_data, f, ensure_ascii=False, indent=2)
        print("💾 Grup listesi güncellendi!")
        return True
    except Exception as e:
        print(f"❌ Grup listesi kaydedilemedi: {e}")
        return False

def refresh_groups_from_instagram():
    """Instagram'dan yeni grup listesi alır ve kaydeder"""
    try:
        if not token or not usero or not android_idim:
            print("❌ Oturum bilgisi yok!")
            return None
        
        print("🔄 Instagram'dan yeni grup listesi alınıyor...")
        threads = get_inbox_groups(token, android_idim, usero)
        
        if not threads:
            print("❌ Grup listesi alınamadı!")
            return None
        
        # Sadece grup thread'lerini filtrele
        groups_data = []
        for thread in threads:
            if thread.get('is_group', False):
                groups_data.append({
                    'thread_id': thread.get('thread_id'),
                    'thread_title': thread.get('thread_title', 'İsimsiz Grup'),
                    'is_group': thread.get('is_group', False),
                    'users_count': len(thread.get('users', []))
                })
        
        # Dosyaya kaydet
        if save_groups_to_json(groups_data):
            print(f"✅ {len(groups_data)} grup başarıyla güncellendi!")
            return groups_data
        else:
            return None
            
    except Exception as e:
        print(f"❌ Grup güncelleme hatası: {e}")
        return None

if __name__ == '__main__':
    debug_flag = os.getenv('FLASK_DEBUG', 'false').lower() == 'true'
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=debug_flag)