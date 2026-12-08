<?php
include_once('./_common.php');
$g5['title'] = "울쎄라";

// ── 텍스트코딩 공통 CSS / JS (다른 서브페이지에서도 이 3줄을 그대로 사용) ──
add_stylesheet('<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">', 1);
add_stylesheet('<link rel="stylesheet" href="'.G5_URL.'/css/sub_text.css?ver=261203">', 2);
add_javascript('<script src="'.G5_JS_URL.'/sub_text.js?ver=261203"></script>', 2);
// ── 추가 CSS (공통 CSS 뒤에 불러옴) ──
add_stylesheet('<link rel="stylesheet" href="'.G5_URL.'/css/sub06.css?ver=261208">', 3);

include_once(G5_PATH.'/'.$g5_head_file);

// ── 시술정보 스키마(JSON-LD) : 페이지마다 이 배열 값만 바꿔서 사용 ──
$ys_page_url = G5_URL.'/sub/sub06.php';
$ys_clinic = array(
	'@type'     => 'MedicalClinic',
	'@id'       => G5_URL.'/#clinic',
	'name'      => '예스피부과의원',
	'url'       => G5_URL.'/',
	'telephone' => '+82-32-752-9730',
	'medicalSpecialty' => 'Dermatology',
	'address'   => array(
		'@type'           => 'PostalAddress',
		'postalCode'      => '23242',
		'addressRegion'   => '인천광역시',
		'addressLocality' => '영종구',
		'streetAddress'   => '영종대로 184 4층 405호',
		'addressCountry'  => 'KR',
	),
);
$ys_schema = array(
	'@context' => 'https://schema.org',
	'@graph'   => array(
		array(
			'@type'       => 'MedicalWebPage',
			'@id'         => $ys_page_url.'#webpage',
			'url'         => $ys_page_url,
			'name'        => '울쎄라(Ulthera) | 예스피부과',
			'description' => '울쎄라는 초음파를 이용한 프리미엄 리프팅 장비로, 피부 표면의 손상 거의 없이 근막(SMAS) 층에 에너지를 집속시켜 늘어진 조직을 수축해 리프팅 효과를 기대할 수 있는 시술입니다.',
			'inLanguage'  => 'ko-KR',
			'about'       => array('@id' => $ys_page_url.'#procedure'),
			'mainEntity'  => array('@id' => $ys_page_url.'#procedure'),
			'publisher'   => array('@id' => G5_URL.'/#clinic'),
		),
		array(
			'@type'         => 'MedicalProcedure',
			'@id'           => $ys_page_url.'#procedure',
			'name'          => '울쎄라',
			'alternateName' => array('Ulthera', '울쎄라 리프팅', '초음파 리프팅', 'HIFU 리프팅'),
			'url'           => $ys_page_url,
			'procedureType' => 'https://schema.org/NoninvasiveProcedure',
			'description'   => '리프팅의 첫 시작, 자연스러운 라인의 탄생. 울쎄라는 초음파 에너지를 근막(SMAS) 층에 집속시켜 늘어진 조직을 수축하는 리프팅 시술로, 턱 라인·볼·광대 라인 등의 처짐 개선이나 전체적인 탄력 개선을 원할 때 진행할 수 있습니다.',
			'howPerformed'  => '실시간 초음파 영상으로 피부 깊이와 구조를 확인하면서 1.5mm, 3.0mm, 4.5mm 팁으로 표층부부터 근막(SMAS) 층까지 초음파 에너지를 전달합니다. 진피 및 근막 층에 생성된 열 응고점(TCP)이 콜라겐을 응고·변성·수축시켜 자연적인 회복 반응과 조직 리모델링을 유도합니다.',
			'bodyLocation'  => '이마, 눈썹, 미간, 눈가, 볼, 심부볼, 입가, 이중턱, 턱선, 목',
			'image'         => G5_URL.'/sub/img/sub06/02_ulthera_device.jpg',
			'provider'      => array('@id' => G5_URL.'/#clinic'),
		),
		$ys_clinic,
		array(
			'@type' => 'BreadcrumbList',
			'itemListElement' => array(
				array('@type' => 'ListItem', 'position' => 1, 'name' => '예스피부과', 'item' => G5_URL.'/'),
				array('@type' => 'ListItem', 'position' => 2, 'name' => '울쎄라',     'item' => $ys_page_url),
			),
		),
	),
);
?>
<script type="application/ld+json">
<?php echo json_encode($ys_schema, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT); ?>

</script>

<div class="subpage_content ys-sub">

	<!-- 상단 비주얼 : h1 = 시술명 -->
	<div class="ys-hero">
		<img src="/sub/img/sub06/01_header_bg.jpg" alt="" class="ys-hero__bg" width="1920" height="458">
		<div class="ys-hero__txt">
			<p class="ys-hero__lead" data-aos="fade-up" data-aos-duration="1000" data-aos-delay="200">세월을 밀어내는 탄력 리프팅</p>
			<h1 class="ys-hero__tit">
				<span class="ys-hero__en" lang="en" data-aos="fade-up" data-aos-duration="1000" data-aos-delay="400">Ulthera</span>
				<span class="ys-hero__ko" data-aos="fade-up" data-aos-duration="1000" data-aos-delay="1000">울쎄라</span>
			</h1>
		</div>
	</div><!--//.ys-hero-->

	<!-- 본문 시작 -->

	<!-- 01. About -->
	<section class="ys-sec ys-sec--sm">
		<div class="ys-inner">
			<h2 class="ys-tit">울쎄라</h2>

			<div class="ys-media">
				<figure class="ys-media__fig ys-media__fig--img">
					<img src="/sub/img/sub06/02_ulthera_device.jpg" alt="울쎄라 초음파 리프팅 장비와 정품 인증 라벨" width="694" height="407">
				</figure>
				<div class="ys-media__body">
					<span class="ys-media__en ys-en" lang="en">About</span>
					<h3 class="ys-stit">리프팅의 첫 시작, 자연스러운 라인의 탄생</h3>
					<div class="ys-txt">
						<p>울쎄라는 초음파를 이용한 프리미엄 리프팅 장비로, 피부 표면의 손상 거의 없이 <br class="ys-pc">근막(SMAS) 층에 에너지를 집속시켜 늘어진 조직을 수축해 <br class="ys-pc">리프팅 효과를 기대할 수 있습니다. 주로 턱 라인/볼/광대 라인 등의 처짐 개선이나, <br class="ys-pc">전체적인 탄력 개선을 원할 때 진행할 수 있는 시술입니다.</p>
					</div>
				</div>
			</div><!--//.ys-media-->

			<ul class="ys-feat">
				<li>
					<img src="/sub/img/sub06/03_icon_lifting.jpg" alt="" width="80" height="80" class="ys-feat__icon">
					<span class="ys-feat__en ys-en" lang="en">Lifting</span>
					<p class="ys-feat__txt">약 6개월에서 1년까지 <br>효과가 지속되는 리프팅 효과</p>
				</li>
				<li>
					<img src="/sub/img/sub06/04_icon_remodeling.jpg" alt="" width="80" height="80" class="ys-feat__icon">
					<span class="ys-feat__en ys-en" lang="en">Skin Remodeling</span>
					<p class="ys-feat__txt">피부속 콜라겐 재생, <br>생성을 통한 피부 리모델링 효과</p>
				</li>
				<li>
					<img src="/sub/img/sub06/05_icon_antiaging.jpg" alt="" width="80" height="80" class="ys-feat__icon">
					<span class="ys-feat__en ys-en" lang="en">Anti-aging</span>
					<p class="ys-feat__txt">잔주름 개선효과</p>
				</li>
			</ul><!--//.ys-feat-->
		</div>
	</section>

	<!-- 02. 열 응고점 -->
	<section class="ys-sec ys-sec--sm">
		<div class="ys-inner ys-split ys-split--fit">
			<div class="ys-split__txt">
				<h3 class="ys-stit">열 응고점으로 리프팅 효과를 유도하는 울쎄라</h3>
				<div class="ys-txt">
					<p>진피 및 근막(SMAS) 층에 생성된 열 응고점(TCP)이 콜라겐을 응고, <br class="ys-pc">변성 및 수축을 통해 자연적으로 회복 반응이 나타나며 <br class="ys-pc">장기간 조직 리모델링을 촉진하고 탄력이 개선되는 효과가 지속됩니다.</p>
				</div>
				<!-- 단계 개수 : --cols / PC 에서 왼쪽으로 내어 맞추기 : --pc-x -->
				<ol class="ys-step" style="--cols:3;--pc-x:-76px;">
					<li class="ys-step__item">
						<b class="ys-step__no">01</b>
						<p class="ys-step__txt">약화된 콜라겐으로 <br>처진 피부</p>
					</li>
					<li class="ys-step__item">
						<b class="ys-step__no">02</b>
						<p class="ys-step__txt">피부 속 목표하는 조직에 <br>초음파 에너지 집중 전달</p>
					</li>
					<li class="ys-step__item">
						<b class="ys-step__no">03</b>
						<p class="ys-step__txt">노화된 콜라겐 <br>재생 및 생성</p>
					</li>
				</ol>
			</div>
			<div class="ys-pair">
				<img src="/sub/img/sub06/06_tip_ultrasound.jpg" alt="울쎄라 팁과 초음파 영상의 1.5mm, 3.0mm, 4.5mm 깊이" width="375" height="408">
				<img src="/sub/img/sub06/07_tip_skin.jpg" alt="피부 속 근막층에 열 응고점이 생성되는 모습" width="376" height="408">
			</div>
		</div>
	</section>

	<!-- 03. 부위별 팁 및 효과 -->
	<section class="ys-sec ys-sec--clip">
		<div class="ys-inner ys-split ys-split--cols ys-split--top" style="--cols:36% 1fr;">
			<div class="ys-split__txt">
				<h2 class="ys-tit">울쎄라 <br><span class="ys-point">부위별 팁 및 효과</span></h2>
				<div class="ys-txt">
					<p>알맞는 팁을 이용하여 표면층과 깊은 기저층에 시술이 가능해 <br class="ys-pc">비침습적인 방법으로 피부층에 따라 맞춤 시술이 가능합니다.</p>
				</div>
				<figure class="ys-fig">
					<img src="/sub/img/sub06/08_skin_layers.jpg" alt="피부층 깊이 1.5mm, 3.0mm, 4.5mm 별 초음파 에너지 전달 위치" width="491" height="238">
				</figure>
			</div>
			<!-- 위치 조정 : 1279px 이하는 --x(왼쪽) --y(위) --w(이미지 폭) % / PC 는 원본 크기 고정, --pc-r(오른쪽) --pc-y(위) px, 영역 높이 --h -->
			<div class="ys-spot ys-spot--tip ys-spot--fluid" style="--ratio:922/586;--h:586px;">
				<img src="/sub/img/sub06/09_handpiece.jpg" alt="울쎄라 핸드피스" class="ys-spot__img" width="651" height="379" style="--x:46%;--y:40%;--w:54%;--pc-r:-143px;--pc-y:207px;">
				<ul class="ys-spot__list">
					<li class="ys-spot__item" style="--x:41.9%;--y:24%;">
						<span class="ys-spot__no" lang="en">1.5mm</span>
						<strong>눈가, 입가</strong>
						표층부 탄력 개선
					</li>
					<li class="ys-spot__item" style="--x:18.1%;--y:39.4%;">
						<span class="ys-spot__no" lang="en">3.0mm</span>
						<strong>앞볼, 이중턱</strong>
						중층부 리프팅 및 볼륨감소
					</li>
					<li class="ys-spot__item" style="--x:20%;--y:66.2%;">
						<span class="ys-spot__no" lang="en">4.5mm</span>
						<strong>턱선, 얼굴라인</strong>
						근막 수축 및 윤곽 리프팅
					</li>
				</ul>
			</div><!--//.ys-spot-->
		</div>
	</section>

	<!-- 04. 시술 부위 -->
	<section class="ys-area ys-area--sm" style="--bg:#e2e1e8;">
		<div class="ys-area__wrap">
			<div class="ys-area__fig">
				<div class="ys-area__canvas">
					<img src="/sub/img/sub06/10_face_bg.jpg" alt="울쎄라 시술 부위를 표시한 얼굴 이미지" class="ys-area__img" width="1920" height="697">
					<!-- 얼굴 위 부위 표시 (오른쪽 목록과 같은 내용이라 스크린리더에서는 숨김) / 위치 : --x --y (%) -->
					<ul class="ys-area__pins" aria-hidden="true">
						<li class="ys-pin ys-pin--white" style="--x:52.8%;--y:13.2%;"><span>이마</span></li>
						<li class="ys-pin ys-pin--left ys-pin--white" style="--x:47.1%;--y:21%;"><span>미간 · 눈썹</span></li>
						<li class="ys-pin ys-pin--left ys-pin--white" style="--x:37%;--y:37%;"><span>눈가</span></li>
						<li class="ys-pin ys-pin--white" style="--x:53.7%;--y:66%;"><span>입가</span></li>
						<li class="ys-pin ys-pin--left ys-pin--white" style="--x:41.9%;--y:71%;"><span>볼 · 심부볼</span></li>
						<li class="ys-pin ys-pin--left ys-pin--white" style="--x:38.6%;--y:80.8%;"><span>이중턱</span></li>
						<li class="ys-pin ys-pin--left ys-pin--white" style="--x:41%;--y:92.3%;"><span>목</span></li>
					</ul>
				</div>
			</div>
			<div class="ys-inner ys-area__body">
				<div>
					<h2 class="ys-area__tit ys-en"><span lang="en">Face</span><span class="ys-blind"> 울쎄라 시술 부위</span></h2>
					<ul class="ys-area__list ys-area__list--col" style="--cols:1;--rows:7;">
						<li>이마</li>
						<li>눈썹 · 미간</li>
						<li>눈가</li>
						<li>볼 · 심부볼</li>
						<li>입가</li>
						<li>이중턱</li>
						<li>목</li>
					</ul>
				</div>
				<p class="ys-area__note">예스피부과 울쎄라 시술은 <br>부위마다, 개인별 맞춤시술을 제공합니다.</p>
			</div>
		</div>
	</section>

	<!-- 05. Q&A : FAQPage microdata -->
	<section class="ys-sec ys-faq" itemscope itemtype="https://schema.org/FAQPage">
		<div class="ys-inner ys-faq__wrap">
			<h2 class="ys-tit">울쎄라 <span class="ys-en ys-point" lang="en">Q&amp;A</span></h2>

			<div class="ys-faq__list">
				<div class="ys-faq__item is-open" itemscope itemprop="mainEntity" itemtype="https://schema.org/Question">
					<h3 class="ys-faq__q">
						<button type="button" class="ys-faq__btn" aria-expanded="true">
							<span class="ys-faq__no">01.</span>
							<span itemprop="name">슈링크와 울쎄라의 차이점은 뭔가요?</span>
						</button>
					</h3>
					<div class="ys-faq__a" itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer">
						<div itemprop="text">두 시술 모두 초음파 에너지로 리프팅 효과를 내지만, 에너지 전달 방식과 깊이가 다릅니다. <br class="ys-pc">울쎄라는 피부 속 깊은 SMAS층까지 정밀하게 자극해 보다 강한 리프팅 효과를 기대할 수 있고, <br class="ys-pc">슈링크는 부드러운 초음파로 탄력 개선과 자연스러운 리프팅에 초점을 둔 시술입니다. <br class="ys-pc">피부 상태와 원하는 결과에 따라 적합한 옵션을 전문의와 상담 후 결정하는 것이 좋습니다.</div>
					</div>
				</div><!--//.ys-faq__item-->

				<div class="ys-faq__item" itemscope itemprop="mainEntity" itemtype="https://schema.org/Question">
					<h3 class="ys-faq__q">
						<button type="button" class="ys-faq__btn" aria-expanded="false">
							<span class="ys-faq__no">02.</span>
							<span itemprop="name">울쎄라와 써마지 차이는 무엇인가요?</span>
						</button>
					</h3>
					<div class="ys-faq__a" itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer">
						<div itemprop="text">울쎄라와 써마지는 모두 탄력 개선과 리프팅 효과를 기대하는 시술이지만, 작동 원리가 다릅니다. <br class="ys-pc">울쎄라는 고강도 초음파(HIFU)를 이용해 피부 깊은 SMAS층까지 정밀하게 자극하는 반면, <br class="ys-pc">써마지는 고주파(RF) 에너지로 피부 전반의 콜라겐 생성과 탄력 강화에 초점을 둡니다. <br class="ys-pc">간단히 말해 울쎄라는 깊은 구조 리프팅, 써마지는 전체적인 탄력 개선에 강점이 있어 <br class="ys-pc">피부 상태와 목표에 따라 선택이 달라집니다.</div>
					</div>
				</div><!--//.ys-faq__item-->
			</div><!--//.ys-faq__list-->
		</div>
	</section>

	<!-- 06. Special -->
	<section class="ys-sec ys-sec--sm ys-sec--last ys-special">
		<div class="ys-inner ys-special__wrap">
			<div class="ys-special__txt">
				<h2 class="ys-tit"><span class="ys-en ys-point" lang="en">Special</span> 울쎄라</h2>
				<p class="ys-special__lead">예스피부과에서 프리미엄 리프팅을 원하신다면 울쎄라와 함께하세요</p>

				<ul class="ys-vlist">
					<li class="ys-vlist__item">
						<span class="ys-vlist__label" lang="en">Monitoring</span>
						<div class="ys-vlist__body">
							<h3 class="ys-vlist__tit">실시간 영상 특허기술 보이는 초음파 리프팅</h3>
							<p class="ys-vlist__txt">실시간 영상을 통해 사람마다 다른 피부 깊이 및 구조를 눈으로 확인해 <br class="ys-pc">안전하고 정밀한 개인별 맞춤 시술이 가능합니다.</p>
						</div>
					</li>
					<li class="ys-vlist__item">
						<span class="ys-vlist__label" lang="en">Naturally</span>
						<div class="ys-vlist__body">
							<h3 class="ys-vlist__tit">자연스러운 시술 결과</h3>
							<p class="ys-vlist__txt">콜라겐 자극을 통해 피부의 질감과 탄력을 개선하여 <br class="ys-pc">더 자연스럽고 오래 지속되는 결과를 기대할 수 있습니다.</p>
						</div>
					</li>
					<li class="ys-vlist__item">
						<span class="ys-vlist__label" lang="en">Safely</span>
						<div class="ys-vlist__body">
							<h3 class="ys-vlist__tit">안전성 입증</h3>
							<p class="ys-vlist__txt">미국식품의약국(FDA)과 한국식약처의 승인을 받음으로써 <br class="ys-pc">HIFU 초음파 리프팅의 효과와 안전성을 입증 받았습니다.</p>
						</div>
					</li>
				</ul>
			</div>

			<div class="ys-special__fig ys-special__fig--single">
				<!-- 장비 + Ulthera 로고 : 통이미지 -->
				<img src="/sub/img/sub06/11_device.jpg" alt="울쎄라 장비 전체 모습과 Ulthera 로고" width="708" height="887">
			</div>
		</div>
	</section>

	<!-- //본문 끝 -->
</div><!--//.subpage_content-->

<?php
include_once('./sub_common_text.php');
include_once('./sub_css.php');
include_once(G5_PATH.'/'.$g5_tail_file);
?>
