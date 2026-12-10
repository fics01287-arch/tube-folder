# -*- coding: utf-8 -*-
"""튜브폴더 v2 사용설명서(HTML) 빌더.
실행: python tools/manual/build_manual.py  → public/!튜브폴더_사용설명서.html 생성(빌드 때 dist 최상위로 복사되어 zip 최상위에 들어감)
캡처 원본은 tools/manual/shots/ (이미지는 base64로 HTML 안에 내장). 앱 기능이 바뀌면 이 파일의 본문을 고친 뒤 다시 실행한다.
"""
import base64, html, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,'..','..','public','!튜브폴더_사용설명서.html')
INSTALL_TXT=os.path.join(HERE,'..','..','public','!설치방법_먼저읽어주세요.txt')
INSTALL_NOTICE=html.escape(open(INSTALL_TXT,encoding='utf-8-sig').read().replace('\r\n','\n'))
APP_VERSION='2.0'
MODIFIED='2026-12-10'   # 표지 날짜: 앱·설명서 최근 수정일(수동 갱신 — CHANGELOG 도입 전까지)

def img(name,alt,cap):
    p=os.path.join(HERE,'shots',name)
    if not os.path.exists(p): return pending(cap)
    b=base64.b64encode(open(p,'rb').read()).decode()
    mime='image/jpeg' if name.endswith('.jpg') else 'image/png'
    return f'<figure><img alt="{alt}" src="data:{mime};base64,{b}"><figcaption>{cap}</figcaption></figure>'
def pending(cap):
    return f'<div class="shot-pending">📷 실제 화면 캡처 예정 — {cap}</div>'
def box(kind,title,body):
    icon={'rec':'✓','mist':'?','note':'!','warn':'⚠'}[kind]
    label={'rec':'권장사항','mist':'자주 하는 실수','note':'주의사항','warn':'경고'}[kind]
    t=f' — {title}' if title else ''
    return f'<div class="box {kind}"><span class="ic">{icon}</span><div><b>{label}{t}</b><br>{body}</div></div>'
def kb(*keys): return '<span class="keys">'+' + '.join(f'<kbd>{k}</kbd>' for k in keys)+'</span>'

SECTIONS=[]
def sec(id,title,html,sub=None): SECTIONS.append((id,title,html,sub or []))

# ---------- 1 프로그램 소개 ----------
sec('intro','1. 튜브폴더는 이런 프로그램입니다',f'''
<p><b>이런 경험, 한 번쯤 있지 않으신가요?</b> 나중에 보려고 저장한 유튜브 영상과 재생목록이 한 줄로만 계속 쌓여서, 시간이 지나면 뭐가 뭔지 찾기 어려워지는 경험 말이에요. 유튜브의 기본 재생목록은 폴더 안에 폴더를 만드는 것(하위 폴더)을 지원하지 않기 때문에 생기는 문제입니다.</p>
<p>튜브폴더는 이 문제를 해결하는 크롬 확장 프로그램입니다. 내 컴퓨터의 탐색기(파일 탐색기)를 쓰듯, 유튜브 영상과 재생목록을 <b>폴더 → 하위 폴더 → 하위 폴더</b>로 원하는 만큼 계층을 나눠 정리할 수 있습니다. 한마디로 <b>"내 컴퓨터 폴더처럼 유튜브 영상을 정리하는 도구"</b>입니다.</p>
<h3>장점과 특징</h3>
<ul class="feat">
<li><b>무제한 하위 폴더</b> — 폴더 안에 폴더를 계속 만들 수 있습니다.</li>
<li><b>6가지 보기 방식</b> — 아이콘 4종(아주 큰·큰·보통·작은) · 목록 · 표(자세히). 탐색기와 같은 감각으로 바꿔 볼 수 있습니다.</li>
<li><b>탐색기 스타일 정렬</b> — 이름·날짜·유형·크기 기준, 오름차순·내림차순. 표 보기에서는 열 머리글을 눌러 바로 정렬합니다.</li>
<li><b>드래그 앤 드롭</b> — 영상·폴더를 끌어서 다른 폴더로 옮기거나 같은 폴더 안에서 순서를 바꿉니다.</li>
<li><b>유튜브에서 바로 담기</b> — 보고 있던 유튜브 영상 위에서 우클릭 한 번으로 원하는 폴더에 저장합니다.</li>
<li><b>재생목록 통째로 가져오기</b> — 재생목록 주소만 붙여넣으면 안의 영상을 한 번에 폴더로 가져옵니다(개수 제한 없음).</li>
<li><b>휴지통</b> — 삭제해도 바로 사라지지 않고, 언제든 복원할 수 있습니다. 휴지통은 폴더 목록 맨 아래에 고정됩니다.</li>
<li><b>백업과 이동</b> — 정리 내용을 파일 하나로 백업하고, 다른 기기에서 업로드해 불러옵니다.</li>
<li><b>클라우드 동기화</b> — 구글 드라이브에 연결해 여러 기기의 정리 내용을 자동으로 맞춥니다.</li>
<li><b>모바일 웹앱(PWA)</b> — 휴대폰 브라우저에서도 홈 화면에 추가해 앱처럼 씁니다.</li>
<li><b>모든 기능 무료</b> — 폴더·영상 개수 제한도, 결제도 없습니다.</li>
</ul>
<h3>시작하기 전에 꼭 알아두세요</h3>
{box('warn','① 데이터 저장 위치','정리 내용은 크롬 브라우저 저장공간(chrome.storage.local)에 저장됩니다. 크롬 프로필을 초기화하거나 확장 프로그램을 완전히 "삭제"하면 정리 데이터도 함께 사라질 수 있습니다. 중요한 정리는 「백업」(<a href="#backup">백업·업로드</a>)로 주기적으로 백업해 두세요.')}
{box('warn','② 설치 폴더 선택 주의','설치할 때는 압축을 푼 폴더 중 <b>manifest.json이 들어있는 폴더 자체</b>를 선택해야 합니다. 자세한 내용은 <a href="#install">설치하기</a>를 참고하세요.')}
{box('warn','③ 되돌릴 수 없는 작업','휴지통에서 「완전 삭제」하거나 「휴지통 비우기」를 하면 되돌릴 수 없습니다. 일반 삭제는 휴지통을 거치므로 '+kb('Ctrl','Z')+'로 복구할 수 있습니다.')}
{box('warn','④ 모바일 브라우저 한계','일반 모바일 크롬은 확장 프로그램을 지원하지 않습니다. 휴대폰에서는 <a href="#mobile">모바일 웹앱(PWA)</a>을 사용하세요. 카카오톡 등 메신저 앱 안에서 열면 구글 로그인이 막힐 수 있으니 반드시 일반 브라우저(Chrome 등)로 여세요.')}
{box('warn','⑤ 클라우드 동기화 설치 조건','zip 파일로 직접 설치한 경우 클라우드 동기화(구글 드라이브)의 구글 로그인이 실패할 수 있어, 동기화는 쓸 수 없다고 생각해 주세요. 기기 간 옮기기는 「백업·업로드」를 쓰세요(<a href="#sync">클라우드 동기화</a>, <a href="#share">다른 사람에게 전달하기</a> 참고).')}
{box('warn','⑥ 삭제 시 데이터 소실','확장 프로그램을 "삭제"하면 정리 데이터도 함께 사라집니다. 잠시 쓰지 않을 예정이라면 삭제 대신 <a href="#disable">임시 중단(끄기)</a>을 쓰세요.')}
<p class="oss">이 프로그램이 사용하는 오픈소스와 라이선스는 앱의 '정보 &gt; 오픈소스 라이선스 보기'에서 볼 수 있습니다. 확장 프로그램 폴더 안의 THIRD_PARTY_NOTICES.txt 파일에도 같은 내용이 있습니다.</p>
''')

# ---------- 2 설치 방법 ----------
sec('install','2. 설치 방법',f'''
<h3 id="install1">2-1. 설치하기</h3>
<p>튜브폴더는 <b>tubefolder-extension-v2</b> 폴더 하나로 설치되는 순수 크롬 확장 프로그램입니다. 전달받은 zip 파일의 압축을 풀기만 하면 바로 설치할 수 있습니다.</p>
<ol class="steps">
<li>전달받은 <code>tubefolder-extension-v2.zip</code> 파일의 압축을 풉니다. 이 설명서(<code>!튜브폴더_사용설명서.html</code>)도 압축을 풀면 같은 폴더 맨 위에 있습니다.</li>
<li>크롬 주소창에 <code>chrome://extensions</code> 를 입력하고 이동합니다. (엣지는 <code>edge://extensions</code>)</li>
<li>화면 <b>오른쪽 위</b>의 「개발자 모드」 스위치를 켭니다.</li>
<li>왼쪽 위에 나타난 「압축해제된 확장 프로그램 로드」 버튼을 누르고, 방금 압축을 푼 <code>tubefolder-extension-v2</code> 폴더(<code>manifest.json</code>이 들어있는 폴더 자체)를 선택합니다.</li>
</ol>

{box('mist','상위 폴더를 선택','여러 프로젝트가 섞인 상위 폴더를 선택하면 오류가 나며 설치가 되지 않거나 확장 프로그램이 빈 화면으로 뜹니다. 반드시 <b>manifest.json 파일이 바로 안에 들어있는 폴더</b> 자체를 선택하세요.')}
{box('rec','','메신저(카카오톡 PC 등)는 zip·실행 파일 전송을 막는 경우가 있습니다. 파일을 전달할 때는 클라우드 공유 링크나 이메일을 쓰세요.')}
<h3 id="pin">2-2. 아이콘 위치 확인하기</h3>
<p>설치 직후에는 아이콘이 툴바에 바로 보이지 않을 수 있습니다. 주소창 오른쪽의 <b>퍼즐 모양 아이콘</b>을 누른 뒤, 목록에서 「튜브폴더」 옆의 <b>핀 아이콘</b>을 눌러 고정해 두면 매번 퍼즐 메뉴를 열지 않고 바로 누를 수 있습니다.</p>
{box('rec','','고정해 두지 않아도 쓸 수는 있지만, 매번 퍼즐 메뉴를 열어야 하므로 고정을 권장합니다.')}
<h3 id="install3">2-3. 설치 안내문(전달용)</h3>
<p>같은 내용이 압축 파일 맨 위의 <code>!설치방법_먼저읽어주세요.txt</code>에도 들어 있습니다. 다른 사람에게 전달할 때 그대로 붙여 넣어 쓸 수 있습니다.</p>
<pre class="notice">{INSTALL_NOTICE}</pre>
''')

# ---------- 3 시작하기 ----------
sec('start','3. 시작하기',f'''
<h3 id="screen">3-1. 관리 화면 한눈에 보기</h3>
<p>툴바의 튜브폴더 아이콘을 누르면 관리 화면이 <b>새 탭</b>으로 열립니다. 이미 열려 있으면 그 탭이 앞으로 나옵니다. 화면은 위에서 아래로 다음과 같이 구성됩니다.</p>
{img('shot_main_root.jpg','튜브폴더 관리 화면','관리 화면(화면 속 폴더는 설명용 샘플입니다)')}
<table class="tbl"><tr><th>위치</th><th>이름</th><th>하는 일</th></tr>
<tr><td>맨 위 줄</td><td>🎁 무료</td><td>무료 제공 안내를 보여 줍니다.</td></tr>
<tr><td>맨 위 줄</td><td>🔗 동기화 / ⚙️</td><td>구글 드라이브 동기화 상태 표시(연결 전에는 「동기화 연결 안 됨」). ⚙️는 동기화 설정을 엽니다.</td></tr>
<tr><td>맨 위 줄</td><td>📦 백업 · ⬆️ 업로드</td><td>정리 내용을 JSON 파일로 저장(백업) / 저장해 둔 파일을 다시 불러오기(업로드).</td></tr>
<tr><td>맨 위 줄</td><td>ℹ️ 정보</td><td>개발자·버전·문의 메일, 오픈소스 라이선스 보기.</td></tr>
<tr><td>경로 표시줄</td><td>🏠 튜브폴더 / …</td><td>지금 보는 폴더 위치. 앞쪽 이름을 누르면 그 폴더로 이동합니다. 폴더 안에서는 「▶ 폴더 재생」도 나타납니다.</td></tr>
<tr><td>검색</td><td>🔍 폴더·영상 이름으로 검색</td><td>이름으로 찾기. 「휴지통도 검색」을 체크하면 휴지통 안도 찾습니다.</td></tr>
<tr><td>입력줄 1</td><td>새 폴더 이름 + 「+ 새 폴더」</td><td>지금 보는 폴더 안에 새 폴더를 만듭니다.</td></tr>
<tr><td>입력줄 2</td><td>유튜브 재생목록 URL + 「📥 재생목록 가져오기」</td><td>재생목록 안의 영상을 통째로 가져옵니다.</td></tr>
<tr><td>도구줄</td><td>정렬 · ↑↓ · 보기</td><td>정렬 기준과 방향, 보기 방식을 고릅니다.</td></tr>
<tr><td>도구줄 오른쪽</td><td>◀ 이전 폴더 · ▲ 상위 폴더 · 실행취소 · 다시 실행</td><td>탐색기처럼 이동하고, 방금 한 작업을 되돌리거나 다시 합니다.</td></tr>
<tr><td>왼쪽</td><td>폴더 트리</td><td>폴더 구조. 맨 아래에 🗑️ 휴지통이 고정되어 있습니다.</td></tr>
<tr><td>오른쪽</td><td>내용 영역</td><td>폴더와 영상이 놓입니다. 열기·선택·우클릭·드래그는 모두 여기서 합니다.</td></tr></table>
<h3 id="addfolder">3-2. 폴더 만들기</h3>
<ul><li>「새 폴더」 입력칸에 이름을 쓰고 <b>+ 새 폴더</b>를 누르면 지금 보고 있는 폴더 안에 만들어집니다.</li>
<li>빈 공간(본문 또는 왼쪽 트리)에서 우클릭 → 「📁 새 폴더」로도 만들 수 있습니다. 트리의 빈 공간에서는 맨 위 폴더 아래에 만들어집니다.</li>
<li>폴더 안으로 들어가 같은 방법을 반복하면 하위 폴더를 계속 만들 수 있습니다(단계 제한 없음).</li></ul>
<h3 id="addvideo">3-3. 영상 담기</h3>
<p>이 앱에는 「동영상 추가」 버튼이 없습니다. 영상은 아래 두 방법으로 담습니다.</p>
<ul><li><b>유튜브에서 바로 담기</b> — 유튜브 화면에서 우클릭(<a href="#youtube">4-5</a>)</li>
<li><b>재생목록 가져오기</b> — 재생목록 주소를 붙여넣고 「📥 재생목록 가져오기」를 누르면, 어느 폴더로 가져올지 고르는 창이 나옵니다. 「가져오기 확인」을 누르면 이미 있는 영상과 이름이 같은 것은 빼고 추가하며, 끝나면 「가져오기 완료」 창이 뜹니다.</li></ul>
{box('rec','','처음에는 유튜브에서 폴더를 먼저 만들고(「🗂️ 폴더 관리」 → 「📁 새 폴더 만들기…」), 그 폴더로 영상을 담으면 편합니다.')}
''')

# ---------- 4 기능별 ----------
sec('features','4. 기능별 상세 안내',f'''
<h3 id="view">4-1. 보기 방식 바꾸기</h3>
<p>도구줄의 <b>보기</b> 상자에서 고릅니다. 고른 방식은 저장되어 다음에 열 때도 유지됩니다.</p>
<table class="tbl"><tr><th>보기</th><th>이럴 때 좋아요</th></tr>
<tr><td>아주 큰 / 큰 / 보통 / 작은 아이콘</td><td>썸네일 중심으로 보거나, 한 화면에 많이 보고 싶을 때</td></tr>
<tr><td>목록</td><td>한 줄씩 이름 위주로 훑어볼 때</td></tr>
<tr><td>표(자세히)</td><td>이름·유튜브 추가일·튜브폴더 추가일·유형·크기를 비교할 때</td></tr></table>
{img('shot_table.jpg','표(자세히) 보기','표(자세히) 보기 — 항목마다 아이콘 변경·이름 변경·이동·삭제 버튼이 있습니다')}
{box('note','','항목이 60개를 넘는 폴더는 화면에 보이는 부분만 그리는 가상 스크롤이 자동으로 켜집니다. 눈에 보이는 결과는 같습니다.')}
<h3 id="sort">4-2. 정렬하기</h3>
<p>「정렬」 상자에서 기준을, 옆의 ↑ / ↓ 버튼으로 오름차순·내림차순을 고릅니다.</p>
<table class="tbl"><tr><th>기준</th><th>뜻</th></tr>
<tr><td>이름순</td><td>이름 가나다·ABC 순</td></tr>
<tr><td>날짜순 (유튜브 추가일)</td><td>영상이 유튜브 재생목록에 추가된 날짜 기준(정보가 없으면 튜브폴더에 가져온 날짜)</td></tr>
<tr><td>날짜순 (튜브폴더 추가일)</td><td>튜브폴더에 처음 담은 날짜 기준</td></tr>
<tr><td>유형순</td><td>폴더와 영상을 종류별로</td></tr>
<tr><td>크기순</td><td>영상은 재생 시간, 폴더는 그 안에 든 항목 수 기준</td></tr>
<tr><td>직접 순서(드래그로 정렬)</td><td>끌어서 내가 정한 순서 그대로</td></tr></table>
{box('note','','「직접 순서」를 쓸 때는 항목을 전부 그려야 해서 가상 스크롤이 꺼집니다.')}
<h3 id="drag">4-3. 드래그로 옮기기 · 순서 바꾸기</h3>
<ul><li>항목의 ⠿ 손잡이를 잡고 끌어 <b>폴더 위</b>에 놓으면 그 폴더로 이동합니다. 왼쪽 폴더 트리나 경로 표시줄에 놓아도 됩니다.</li>
<li>같은 폴더 안에서 순서를 바꾸려면 정렬을 「직접 순서(드래그로 정렬)」로 두고 끕니다.</li></ul>
{img('shot_manual_order.jpg','직접 순서 정렬','정렬을 「직접 순서(드래그로 정렬)」로 바꾼 모습')}
<h3 id="context">4-4. 선택하기 · 우클릭 메뉴</h3>
<p>항목의 체크박스를 눌러 선택합니다. <kbd>Shift</kbd>+클릭으로 범위를 선택할 수 있습니다. 선택하면 위쪽에 「N개 선택됨」 막대가 나타나 <b>선택 해제 · 재생(영상일 때) · 복사 · 일괄 이동 · 잘라내기 · 일괄 휴지통 이동</b>을 고를 수 있습니다.</p>
<table class="tbl"><tr><th>우클릭한 곳</th><th>나오는 메뉴</th></tr>
<tr><td>빈 공간</td><td>📁 새 폴더 · 붙여넣기(복사·잘라내기 한 것이 있을 때만 사용 가능)</td></tr>
<tr><td>폴더</td><td>복사 · 삭제 · 이동 · 잘라내기 · 붙여넣기</td></tr>
<tr><td>영상</td><td>복사 · 삭제 · 이동 · 잘라내기 · 💬 카카오톡으로 공유 · ✉️ 문자로 공유 · 붙여넣기</td></tr></table>
{img('shot_ctx_folder.jpg','폴더 우클릭 메뉴','폴더를 우클릭한 모습(우클릭하면 그 항목이 선택됩니다)')}
{img('shot_ctx_video.jpg','영상 우클릭 메뉴','영상을 우클릭하면 공유 메뉴가 추가로 나옵니다')}
{box('note','','공유 메뉴는 제목과 링크를 복사해 줍니다. 카카오톡이나 문자 앱을 열어 직접 붙여넣기(<kbd>Ctrl</kbd>+<kbd>V</kbd>) 하세요.')}
<h3 id="play">4-5-1. 영상 재생</h3>
<ul><li>영상을 누르면 화면 안에서 재생됩니다. 폴더 안에서 「▶ 폴더 재생」을 누르거나, 영상을 여러 개 선택해 「▶ 재생」을 누르면 재생 방식을 고르는 창이 열립니다.</li>
<li>재생 순서: 「정렬된 순서대로 순차 재생」 또는 「무작위로 재생」 / 반복: 「1회만 재생」 또는 「끝까지 재생 후 처음부터 무한 반복」</li>
<li>「▶ 재생 시작」을 누르면 시작됩니다.</li></ul>
<h3 id="youtube">4-5. 유튜브에서 바로 담기</h3>
<p>관리 화면을 열지 않고, 유튜브를 보다가 그 자리에서 폴더에 저장합니다.</p>
<ol class="steps"><li>유튜브에서 영상이나 영상 링크 위를 마우스 오른쪽 버튼으로 누릅니다.</li>
<li>튜브폴더 메뉴의 「📁 이 동영상만 폴더에 추가」에서 원하는 폴더까지 펼치고 「📁 여기에 추가 …」를 누릅니다.</li>
<li>재생목록 화면이라면 「🎵 이 재생목록 가져오기」로 재생목록 전체를 가져올 수 있습니다.</li>
<li>「🗂️ 폴더 관리」에서는 유튜브를 떠나지 않고 「📁 새 폴더 만들기…」, 「✏️ 폴더 이름 바꾸기」, 「🗑️ 폴더 삭제」, 「🖥️ 튜브폴더 열기」를 쓸 수 있습니다.</li></ol>
{box('note','','이 메뉴는 youtube.com, music.youtube.com, youtu.be 페이지에서만 나타납니다. 휴대폰 웹앱에는 없습니다.')}
<h3 id="trash">4-6. 이름 바꾸기 · 삭제와 휴지통</h3>
<ul><li><b>폴더 이름 바꾸기</b>: 폴더 하나를 선택하고 {kb('F2')}, 또는 항목의 ✏️ 버튼. 이름을 쓰고 저장합니다. (영상 이름은 바꿀 수 없습니다.)</li>
<li><b>삭제</b>: 선택 후 {kb('Delete')} 또는 우클릭 「삭제」 → 확인 창에서 「휴지통으로 이동」. 바로 사라지지 않고 휴지통으로 갑니다.</li>
<li><b>되돌리기</b>: {kb('Ctrl','Z')} 또는 「실행취소」. 휴지통을 열어 항목의 「복원」을 눌러도 됩니다.</li>
<li><b>휴지통 보관 기간</b>: 휴지통 안에서 7·14·30·60·90일 또는 「자동 삭제 안 함」 중 고릅니다. 기본은 30일이며, 지난 항목은 자동으로 지워집니다.</li>
<li><b>완전히 지우기</b>: 휴지통에서 「🗑️ 휴지통 비우기」를 누르고 확인하면 「영구 삭제」됩니다.</li></ul>
{box('warn','','영구 삭제는 되돌릴 수 없습니다. 보관 기간을 줄이면 그 순간 기간이 지난 항목이 바로 완전 삭제될 수 있습니다.')}
<h3 id="backup">4-7. 백업 · 업로드</h3>
<p>정리한 내용 전체를 파일 하나로 저장해 두었다가 다시 불러옵니다. 다른 기기로 옮길 때도 씁니다.</p>
<ol class="steps"><li>맨 위의 「📦 백업」을 누르고 「⬇️ 다운로드」를 누르면 JSON 파일이 저장됩니다.</li>
<li>다시 불러올 때는 「⬆️ 업로드」(또는 백업 창의 「⬆️ 업로드」)를 눌러 그 파일을 고릅니다.</li></ol>
{img('shot_backup.jpg','백업 창','「📦 백업」을 누르면 나오는 창')}
{box('rec','','큰 정리를 하기 전이나 한 달에 한 번쯤 백업해 두면 안심입니다.')}
<h3 id="keys">4-8. 단축키 모음</h3>
<table class="tbl keytbl"><tr><th>단축키</th><th>동작</th></tr>
<tr><td>{kb('Ctrl','Z')}</td><td>실행취소</td></tr>
<tr><td>{kb('Ctrl','Y')} / {kb('Ctrl','Shift','Z')}</td><td>다시 실행</td></tr>
<tr><td>{kb('F2')}</td><td>폴더 이름 바꾸기(폴더 하나만 선택했을 때)</td></tr>
<tr><td>{kb('Delete')}</td><td>선택 항목 삭제(휴지통으로 이동 확인 창)</td></tr>
<tr><td>{kb('Ctrl','C')} / {kb('Ctrl','X')} / {kb('Ctrl','V')}</td><td>복사 / 잘라내기 / 붙여넣기(휴지통 안에서는 사용 불가)</td></tr></table>
<h3 id="free">4-9. 모든 기능 무료</h3>
<p>폴더 개수, 폴더당 영상 개수, 재생목록 가져오기에 제한이 없고 클라우드 동기화도 포함되어 있습니다. 맨 위의 「🎁 무료」를 누르면 무료 제공 안내가 나옵니다.</p>
{box('note','','2026년 11월 27일 이전에 PRO를 결제하셨다면 개발자 이메일(fics01287@gmail.com)로 문의해 주세요.')}
<h3 id="sync">4-10. 기기 간 동기화(구글 드라이브)</h3>
<p>구글 드라이브에 연결하면 여러 기기의 정리 내용을 자동으로 맞춥니다. 연결하지 않으면 데이터는 이 브라우저에만 저장됩니다.</p>
{img('shot_sync.jpg','기기 간 동기화 창','「동기화」 버튼을 누르면 나오는 안내 창(연결 전)')}
<ol class="steps"><li>「🔗 구글 드라이브 연결」을 누르면 구글 창이 열립니다.</li>
<li>구글 계정을 고릅니다.</li>
<li>「앱 자체 구성 데이터 보기·관리」 권한에서 <b>허용</b>을 누릅니다.</li>
<li>창이 저절로 닫히면 연결 완료입니다. 다음부터는 로그인 창이 다시 뜨지 않습니다.</li></ol>
<ul><li>데이터는 구글 드라이브의 이 앱 전용 숨김 영역에 저장되어 다른 파일과 섞이지 않습니다.</li>
<li>드라이브 용량은 수 MB 이내로 사용합니다.</li></ul>
{box('warn','','이 설명서의 방법(zip을 풀어 직접 불러오기)으로 설치한 경우 구글 로그인 인증이 실패할 수 있어 동기화는 쓸 수 없다고 보세요. 기기 간 옮기기는 「백업·업로드」를 쓰는 것을 권합니다.')}
<h3 id="info">4-11. 정보 창</h3>
<p>「ℹ️ 정보」에는 개발자, 버전, 최초 개발일, 최근 수정일, 문의 메일이 있습니다. 「사용설명서 열기」를 누르면 이 설명서가 새 탭으로 열리고, 「오픈소스 라이선스 보기」로 사용한 오픈소스 목록을 볼 수 있습니다.</p>
{img('shot_info.jpg','정보 창','정보 창(이 그림은 「사용설명서 열기」 버튼이 생기기 전 화면입니다)')}
<h3 id="mobile">4-12. 휴대폰에서 쓰기 (모바일 웹앱)</h3>
{box('warn','','일반 모바일 크롬은 확장 프로그램을 지원하지 않습니다. 대신 같은 화면의 웹앱(PWA)을 쓸 수 있습니다.')}
<ol class="steps"><li>공유받은 웹앱 주소를 휴대폰 브라우저(Chrome 등)로 엽니다. 카카오톡 안에서 열었다면 「다른 브라우저로 열기」를 먼저 고르세요.</li>
<li>브라우저 메뉴에서 「홈 화면에 추가」(또는 「설치」)를 누르면 홈 화면에 아이콘이 생깁니다.</li>
<li>PC와 데이터를 맞추려면 <a href="#sync">동기화</a>를 쓰거나 <a href="#backup">백업·업로드</a>로 파일을 옮기세요.</li></ol>
{box('note','','웹앱에는 유튜브 우클릭 메뉴가 없으므로, 영상은 「재생목록 가져오기」나 PC에서 담은 뒤 동기화로 가져옵니다.')}
''')

# ---------- 5 삭제·중단 ----------
sec('remove','5. 삭제·중단 방법',f'''
<h3 id="disable">5-1. 임시 중단하기 (사용하지 않을 때 끄기)</h3>
<p>당분간 쓰지 않을 예정이라면 삭제하는 대신 잠시 꺼 두는 것을 권장합니다. 꺼 두면 아이콘이 흐리게 표시되고 우클릭 메뉴에서 사라지지만, 정리해 둔 폴더·동영상 데이터는 그대로 보존됩니다.</p>
<ol class="steps"><li>크롬 주소창에 <code>chrome://extensions</code> 를 입력하고 이동합니다.</li>
<li>튜브폴더 카드 오른쪽 아래의 파란 스위치를 누르면 회색으로 바뀌며 꺼집니다.</li></ol>

{box('rec','','삭제와 달리 데이터가 남아 있으므로 몇 주~몇 달 뒤에 다시 켜도 정리했던 폴더가 그대로 있습니다. 같은 스위치를 한 번 더 눌러 파란색(켜짐)으로 되돌리면 됩니다.')}
<h3 id="uninstall">5-2. 확장 프로그램 삭제하기</h3>
<p>더 이상 쓰지 않을 것이 확실할 때만 삭제하세요. 방법은 두 가지입니다.</p>
<ul><li><b>방법 A</b> — 툴바의 튜브폴더 아이콘을 마우스 오른쪽 버튼으로 누르고 「Chrome에서 삭제…」 → 확인 창에서 한 번 더 「삭제」</li>
<li><b>방법 B</b> — <code>chrome://extensions</code> 페이지에서 튜브폴더 카드 아래쪽 「삭제」 버튼</li></ul>
{box('warn','','삭제하면 정리해 둔 폴더·동영상 데이터도 함께 완전히 사라지며 되돌릴 수 없습니다. 삭제 전에 아래 권장사항을 꼭 확인하세요.')}
{box('rec','','삭제하기 전에 「백업」으로 백업 파일(<code>tubefolder-backup-날짜.json</code>)을 만들어 두면, 나중에 다시 설치했을 때 「업로드」로 정리 상태를 그대로 복구할 수 있습니다.')}
''')

# ---------- 6 전달 ----------
sec('share','6. 다른 사람에게 전달하기','''
<p>튜브폴더는 하나의 zip 파일로 압축해 가족·동료에게 그대로 전달할 수 있습니다. 전달받는 사람은 압축을 풀고 <a href="#install">설치하기</a>와 같은 순서로 「압축해제된 확장 프로그램 로드」만 하면 바로 쓸 수 있습니다. Node.js나 개발 도구를 따로 설치할 필요가 없습니다.</p>
<ol class="steps"><li>빌드된 결과물(dist 폴더) 전체를 <code>tubefolder-extension-v2</code> 라는 이름의 폴더로 옮기거나 이름을 바꿉니다.</li>
<li>그 폴더를 zip으로 압축합니다(안에 manifest.json이 바로 보이도록, 폴더 자체를 압축).</li></ol>
'''+box('note','새 버전으로 업데이트할 때','이 방식은 자동으로 갱신되지 않습니다. 새 zip을 받으면 먼저 「백업」으로 파일을 저장해 둔 뒤, <b>같은 폴더에 덮어쓰고</b> <code>chrome://extensions</code>에서 튜브폴더 카드의 새로고침(↻) 아이콘을 누르세요. 폴더 위치를 바꾸면 다른 확장 프로그램으로 인식되어 정리 내용이 비어 보일 수 있으니, 그때는 「업로드」로 백업 파일을 불러오면 됩니다.')+box('warn','','zip으로 직접 설치해도 폴더·동영상 정리 기능 전체는 똑같이 작동합니다. 다만 <a href="#sync">클라우드 동기화(구글 드라이브)</a>만은 예외입니다. zip으로 설치한 경우 동기화는 쓸 수 없으니 「백업·업로드」를 이용하세요.'))

# ---------- 7 FAQ ----------
sec('faq','7. 자주 묻는 질문 · 문제 해결',f'''
<div class="qa"><h4>설치 시 "Filenames starting with "_" are reserved…" 오류가 나요</h4>
<p>확장 프로그램 폴더를 선택할 때 여러 프로젝트가 섞인 상위 폴더를 선택하면 발생합니다.</p>
{box('rec','해결 방법','폴더 선택 창에서 manifest.json이 있는 <code>tubefolder-extension-v2</code> 폴더 자체를 선택하세요.')}</div>
<div class="qa"><h4>아이콘을 눌렀는데 아무 반응이 없어요</h4><ul><li><code>chrome://extensions</code> 에서 튜브폴더 카드의 스위치가 켜져 있는지 확인하세요.</li><li>이미 관리 화면 탭이 열려 있다면 새로 열리지 않고 기존 탭이 앞으로 나옵니다(정상 동작입니다).</li></ul></div>
<div class="qa"><h4>유튜브 우클릭 메뉴에 「튜브폴더」가 안 보여요</h4><ul><li>youtube.com, music.youtube.com, youtu.be 페이지에서만 나타납니다.</li><li>확장 프로그램을 설치·업데이트한 직후라면 페이지를 새로고침 해 보세요.</li></ul></div>
<div class="qa"><h4>정리한 내용이 사라졌어요</h4><ul><li>크롬 프로필 초기화, 확장 프로그램 삭제(끄기가 아닌 완전 삭제) 시 데이터도 함께 삭제됩니다.</li><li>「백업」으로 만들어 둔 백업 파일(<code>tubefolder-backup-날짜.json</code>)이 있다면 「업로드」로 복구할 수 있습니다. 평소 정기적인 백업을 권장합니다.</li></ul></div>
<div class="qa"><h4>예전처럼 "무료 한도에 도달했다"는 안내가 떠요</h4><ul><li>지금은 폴더·영상 개수 제한이 없습니다. 예전 버전을 쓰고 계신 것이니 최신 버전으로 업데이트하세요.</li><li>최신 버전인데도 계속 나타나면 개발자 이메일로 알려 주세요.</li></ul></div>
<div class="qa"><h4>클라우드 동기화가 「재연결 필요」로 표시돼요</h4><ul><li>구글 로그인 세션이 만료되면 나타나는 정상적인 안내입니다. <a href="#sync">클라우드 동기화</a>를 참고해 다시 연결하면 됩니다.</li><li>카카오톡 등 인앱 브라우저에서는 구글 로그인 자체가 막힐 수 있으니, 반드시 일반 브라우저에서 연결하세요.</li></ul></div>
<p>버그나 개선 아이디어는 개발자 이메일 <a href="mailto:fics01287@gmail.com">fics01287@gmail.com</a> 로 알려 주세요.</p>
''')

# ---------- 8 버전 이력 ----------
sec('history','8. 버전 이력',f'''
<table class="tbl"><tr><th>버전</th><th>날짜</th><th>주요 변경</th></tr>
<tr><td>2.0</td><td>2026-08-23</td><td>튜브폴더 v2 첫 사용자 매뉴얼(PDF)</td></tr>
<tr><td>2.0</td><td>2026-11-27</td><td>모든 기능 무료 제공으로 전환(폴더·영상 개수 제한 해제, 클라우드 동기화 포함), 오픈소스 라이선스 보기 추가</td></tr>
<tr><td>2.0</td><td>{MODIFIED}</td><td>사용설명서를 HTML 파일로 새로 작성(무료 기준으로 전면 정리)</td></tr></table>
<p class="meta">이 표는 실제 버전 번호 방식(CHANGELOG)을 도입하기 전의 임시 정리입니다. 앱 버전 번호는 2.0 그대로입니다.</p>
''')

CSS='''
:root{--ink:#1f2937;--sub:#6b7280;--line:#e5e7eb;--bg:#f3f5f9;--card:#fff;--accent:#2563b0}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Malgun Gothic","Apple SD Gothic Neo","Noto Sans KR",system-ui,sans-serif;line-height:1.75;font-size:16px}
.page{max-width:900px;margin:0 auto;background:var(--card);padding:36px 44px 60px;border-left:1px solid var(--line);border-right:1px solid var(--line)}
.cover{text-align:center;padding:90px 0 70px;border-bottom:3px solid var(--accent);margin-bottom:34px}
.cover h1{font-size:2.3rem;color:var(--accent);margin:.2em 0}.cover .sub{font-size:1.15rem;color:var(--sub)}.cover .ver{margin-top:28px;font-size:1.05rem}
h2{font-size:1.5rem;color:var(--accent);border-bottom:2px solid var(--accent);padding-bottom:6px;margin:48px 0 14px}
h3{font-size:1.18rem;margin:30px 0 8px;color:#1e3a5f}h4{font-size:1.02rem;margin:18px 0 4px}
#toc ol{padding-left:22px}#toc li{margin:4px 0}#toc ul{margin:2px 0 6px;padding-left:20px;color:var(--sub);font-size:.95rem}
a{color:var(--accent)}code{background:#eef1f6;padding:1px 6px;border-radius:4px;font-size:.92em}
kbd{display:inline-block;min-width:1.7em;text-align:center;padding:1px 7px;border:1px solid #aab2bf;border-bottom-width:3px;border-radius:5px;background:#fafbfc;font-family:inherit;font-size:.88em;font-weight:600;color:#374151}
.keys kbd{margin:0 1px}
.steps{padding-left:24px}.steps li{margin:6px 0}
.tbl{border-collapse:collapse;width:100%;margin:12px 0;font-size:.95rem}.tbl th{background:#f1f4f9;text-align:left}.tbl th,.tbl td{border:1px solid var(--line);padding:7px 11px;vertical-align:top}
figure{margin:16px 0;text-align:center}figure img{max-width:100%;border:1px solid var(--line);border-radius:6px}figcaption{font-size:.88rem;color:var(--sub);margin-top:6px}
.shot-pending{border:2px dashed #b9c2d0;color:#6b7280;background:#f8fafc;border-radius:8px;padding:18px;text-align:center;margin:14px 0;font-size:.92rem}
.box{display:flex;gap:12px;align-items:flex-start;border-radius:8px;padding:11px 15px;margin:12px 0;border-left:6px solid}
.box .ic{flex:0 0 28px;height:28px;border-radius:50%;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:1rem}
.box.rec{background:#eefaf1;border-color:#2e9e57}.box.rec .ic{background:#2e9e57}
.box.mist{background:#fff3e6;border-color:#e8731a}.box.mist .ic{background:#e8731a}
.box.note{background:#fff9db;border-color:#d4a300}.box.note .ic{background:#d4a300}
.box.warn{background:#fdecec;border-color:#d33}.box.warn .ic{background:#d33}
.legend{display:flex;flex-wrap:wrap;gap:8px 22px;font-size:.92rem;margin:10px 0 18px}
.notice{background:#f6f8fb;border:1px solid var(--line);border-radius:8px;padding:14px 18px;white-space:pre-wrap;font-family:inherit;font-size:.92rem;line-height:1.7}
.oss{font-size:.92rem;color:var(--sub);border-top:1px solid var(--line);padding-top:10px;margin-top:22px}
.feat li{margin:5px 0}.meta{color:var(--sub);font-size:.9rem}
#toTop{position:fixed;bottom:18px;left:8px;background:var(--accent);color:#fff;text-decoration:none;padding:9px 14px;border-radius:22px;font-size:.9rem;box-shadow:0 2px 8px rgba(0,0,0,.25);opacity:0;pointer-events:none;transition:opacity .2s;z-index:50}
#toTop.show{opacity:1;pointer-events:auto}
@media print{#toTop{display:none}.page{border:0;padding:0}.shot-pending{display:none}}
'''
JS='''
(function(){
  var btn=document.getElementById('toTop'),toc=document.getElementById('toc'),pg=document.querySelector('.page');
  function place(){
    var r=pg.getBoundingClientRect(),cs=getComputedStyle(pg),pad=parseFloat(cs.paddingLeft)||0,w=btn.offsetWidth||70;
    var left=r.left+pad-w*1.5-14; btn.style.left=Math.max(8,left)+'px';
  }
  function upd(){
    var past=toc.getBoundingClientRect().bottom<0;
    btn.classList.toggle('show',past); place();
  }
  window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);upd();
})();
'''
def build():
    toc=[]
    for id,t,_,_ in SECTIONS:
        toc.append(f'<li><a href="#{id}">{t}</a></li>')
    leg=('<div class="legend"><span>'+box('rec','','').split('<div><b>')[0]+'</span></div>')
    body=[f'''<div class="cover"><div style="font-size:3rem">🗂️</div><h1>튜브폴더 (TubeFolder) v2</h1>
<div class="sub">유튜브 동영상 · 뮤직을 내 컴퓨터 탐색기처럼<br>무제한 하위 폴더로 정리하는 크롬 확장 프로그램</div>
<div class="ver"><b>사용설명서 · v{APP_VERSION}</b> ({MODIFIED})<br>개발자: 산들바람 · 처음 사용하시는 분을 위한 안내서</div></div>
<div id="toc"><h2 style="margin-top:0">목차</h2><ol>{''.join(toc)}</ol>
<div class="legend"><b>안내 상자 색:</b>
<span style="color:#2e9e57">✓ 권장사항(녹색)</span><span style="color:#e8731a">? 자주 하는 실수(주황)</span><span style="color:#b38b00">! 주의사항(노랑)</span><span style="color:#d33">⚠ 경고(빨강)</span></div></div>''']
    for id,t,h,_ in SECTIONS:
        body.append(f'<h2 id="{id}">{t}</h2>{h}')
    html=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>튜브폴더 v2 사용설명서</title><style>{CSS}</style></head>
<body><main class="page">{''.join(body)}</main><a id="toTop" href="#toc">↑ 목차</a><script>{JS}</script></body></html>'''
    open(OUT,'w',encoding='utf-8',newline='\n').write(html)
    print('written',os.path.normpath(OUT),len(html),'bytes')
build()
