<?php
/**
 * 대치성모여성의원 · 피부클리닉 · 올타이트(Alltite) 상세
 *
 * 기존 sub 페이지(clinic_skin.php 등)와 같은 틀에서 <main class="grow pt-[61px] sm:pt-[65px]"> 안에 들어가는 본문입니다.
 * - 공통 head / header / footer / JS(reveal.js 등)는 기존 sub 페이지와 동일하게 사용
 * - <head> 에 아래 한 줄 추가 (style.css 다음)
 *     <link rel="stylesheet" href="../../css/alltite.css">
 * - 이미지 : /img/alltite/
 */
?>
<div class="w-full bg-[#fbfaf8] at-page">

    <!-- 서브 비주얼 -->
    <div class="relative w-full h-[170px] sm:h-[300px] flex items-center justify-center overflow-hidden bg-[#c3b6a9]" data-reveal="load">
        <div class="absolute inset-0 w-full h-full">
            <img src="../../img/bg_sub_3_1.jpg" alt="올타이트 Banner" class="absolute inset-0 w-full h-full object-cover object-center scale-105 animate-[subHeroZoom_20s_ease-out_infinite_alternate]">
        </div>
        <div class="relative z-10 text-center px-4 select-none">
            <h1 class="text-3xl sm:text-4xl font-serif text-white drop-shadow-[0_2px_10px_rgba(63,49,36,0.3)] fade-up delay-1">올타이트</h1>
        </div>
    </div>

    <!-- 인트로 -->
    <div class="mx-auto px-6 sm:px-12 lg:px-24 mt-16 sm:mt-24 select-none transition-all duration-300" data-reveal="load">
        <div class="text-center mx-auto mb-16 sm:mb-24">
            <span class="text-[10px] sm:text-xs tracking-[0.3em] text-[#6a5445] uppercase font-serif block mb-4 fade-up delay-1">Alltite · DLTD® Technology</span>
            <h2 class="text-2xl sm:text-3xl lg:text-4xl text-[#4a4238] font-serif leading-tight whitespace-pre-line fade-up delay-2">빠르게 예뻐지고 싶을 땐,
                올타이트 리프팅</h2>
            <div class="w-8 h-px bg-[#6a5445]/40 mx-auto my-6 fade-up delay-3"></div>
            <p class="text-base sm:text-lg text-[#4a4238]/80 leading-relaxed whitespace-pre-line fade-up delay-4">시술 직후부터 보이는 변화</p>
        </div>
    </div>

    <!-- 올타이트 소개 -->
    <div>
        <div class="relative w-full select-none bg-[#E9E0D5] pb-0 mb-10 sm:mb-32" data-reveal>
            <div class="relative max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-2 pt-14 md:pt-20 pb-14 md:pb-20">
                <div class="slide-in-left">    <div class="px-6 sm:px-8 pb-0 md:mb-[-120px] mb-14">
                        <img src="../../img/alltite/alltite_model01.jpg" alt="올타이트 리프팅" width="780" height="1025" loading="lazy" class="at-cover at-cover--face w-full h-auto block scale-100 hover:scale-103 transition-transform duration-[1.5s] ease-[cubic-bezier(0.25,1,0.5,1)]">
                    </div>
                </div>
                <div class="slide-in-right">    <div class="flex flex-col px-8 sm:px-14 mb-0">
                        <span class="text-lg sm:text-xl block mb-[7px] text-[#A58B74]">시술 직후부터 보이는 변화</span>        <h3 class="text-2xl sm:text-3xl leading-snug mb-6 whitespace-pre-line text-[#6A5445]">올타이트 리프팅</h3>
                        <p class="text-base sm:text-lg leading-relaxed whitespace-pre-line text-[#808080]">올타이트는 DLTD® 기술을 이용해 피부 속 진피층과 깊은 지지층에 에너지를 전달하는 리프팅 시술입니다.

                            피부 표면의 부담을 줄이면서 탄력이 저하된 피부층에 열에너지를 전달하여 콜라겐 재생과 피부 타이트닝, 늘어진 얼굴선 개선에 도움을 줍니다.</p>
                    </div>
                </div>
            </div>
        </div>
        <div class="w-full  -mt-20 sm:-mt-32 relative z-10">
            <div class="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-2">
                <div class="hidden md:block"></div>
                <div class="px-8 sm:px-14 pt-8 pb-14 sm:pb-20" data-reveal data-threshold="0.15">
                    <div class="w-full h-px bg-[#4a4238]/0 mb-8"></div>
                    <p class="text-lg sm:text-2xl font-medium uppercase mb-6 fade-up delay-1 text-[#A58B74]">기대 효과</p>
                    <div class="flex flex-col gap-y-2">
                        <ul class="space-y-2 fade-up delay-2 text-[#808080]">
                            <li class="text-base sm:text-lg leading-relaxed flex items-start gap-2"><span>• 시술 직후 즉각 리프팅</span></li><li class="text-base sm:text-lg leading-relaxed flex items-start gap-2"><span>• 받을수록 쌓이는 탄력</span></li><li class="text-base sm:text-lg leading-relaxed flex items-start gap-2"><span>• 통증 및 다운타임 최소화</span></li><li class="text-base sm:text-lg leading-relaxed flex items-start gap-2"><span>• 볼패임 걱정 없는 리프팅</span></li>            </ul>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- 리프팅, 이런 점이 아쉬웠다면 -->
    <section class="at-sec at-bg-cream select-none" data-reveal data-threshold="0.15">
        <div class="at-wrap">
            <div class="at-head">
                <span class="at-eyebrow font-serif fade-up delay-1">Your lifting experience, reimagined.</span>
                <h2 class="at-title font-serif fade-up delay-2"><strong>리프팅,</strong><br>이런 점이 아쉬웠다면</h2>
                <div class="at-bar fade-up delay-3"></div>
            </div>
            <div class="at-worry-wrap fade-up delay-3">
            <ul class="at-worry">
                <li><span>받고 나서도 <strong>효과가 있는건지 모르겠어요</strong></span></li>
                <li><span>아파서 다음 <strong>시술이 망설여져요</strong></span></li>
                <li><span>리프팅 후 <strong>볼이 꺼질까 봐 걱정돼요</strong></span></li>
            </ul>
            <ul class="at-worry">
                <li><span>다이어트 후 <strong>얼굴이 처지고 꺼져 보여요</strong></span></li>
                <li><span>결혼식 한 달 전이라, <strong>바로 효과 보고 싶어요</strong></span></li>
                <li><span>고주파+초음파 다 받기에 <strong>비용이 부담돼요</strong></span></li>
                <li><span>한 시술로 피부 <strong>모든 층을 관리하고 싶어요</strong></span></li>
            </ul>
            </div>
        </div>
    </section>

    <!-- 전후 사례 -->
    <section class="at-sec at-bg-ivory select-none">
        <div class="at-wrap">
            <div class="at-head" data-reveal data-threshold="0.15">
                <span class="at-eyebrow font-serif fade-up delay-1">See the Clinical Results</span>
                <h2 class="at-title font-serif fade-up delay-2">시술 직후 바로 시작되는<br><strong>변화를 확인하세요</strong></h2>
                <div class="at-bar fade-up delay-3"></div>
            </div>
            <div class="at-cases">
                <div data-reveal data-threshold="0.15">
                    <div class="fade-up delay-1">
                        <p class="at-case-no font-serif">CASE 01</p>
                        <div class="at-pair">
                            <figure><img src="../../img/alltite/alltite_case01_before.jpg" alt="CASE 01 시술 직전" width="342" height="400" loading="lazy"><figcaption>시술 직전</figcaption></figure>
                            <figure><img src="../../img/alltite/alltite_case01_after.jpg" alt="CASE 01 시술 직후" width="342" height="400" loading="lazy"><figcaption>시술 직후</figcaption></figure>
                        </div>
                    </div>
                </div>
                <div data-reveal data-threshold="0.15">
                    <div class="fade-up delay-2">
                        <p class="at-case-no font-serif">CASE 02</p>
                        <div class="at-pair">
                            <figure><img src="../../img/alltite/alltite_case02_before.jpg" alt="CASE 02 시술 직전" width="342" height="400" loading="lazy"><figcaption>시술 직전</figcaption></figure>
                            <figure><img src="../../img/alltite/alltite_case02_after.jpg" alt="CASE 02 시술 직후" width="342" height="400" loading="lazy"><figcaption>시술 직후</figcaption></figure>
                        </div>
                    </div>
                </div>
                <div data-reveal data-threshold="0.15">
                    <div class="fade-up delay-1">
                        <p class="at-case-no font-serif">CASE 03</p>
                        <div class="at-pair">
                            <figure><img src="../../img/alltite/alltite_case03_before.jpg" alt="CASE 03 시술 직전" width="342" height="400" loading="lazy"><figcaption>시술 직전</figcaption></figure>
                            <figure><img src="../../img/alltite/alltite_case03_after.jpg" alt="CASE 03 시술 직후" width="342" height="400" loading="lazy"><figcaption>시술 직후</figcaption></figure>
                        </div>
                    </div>
                </div>
                <div data-reveal data-threshold="0.15">
                    <div class="fade-up delay-2">
                        <p class="at-case-no font-serif">CASE 04</p>
                        <div class="at-pair">
                            <figure><img src="../../img/alltite/alltite_case04_before.jpg" alt="CASE 04 시술 직전" width="342" height="400" loading="lazy"><figcaption>시술 직전</figcaption></figure>
                            <figure><img src="../../img/alltite/alltite_case04_after.jpg" alt="CASE 04 시술 3개월 후" width="342" height="400" loading="lazy"><figcaption>3개월 후</figcaption></figure>
                        </div>
                    </div>
                </div>
            </div>
            <p class="at-note">* 개인에 따라 시술 결과는 차이가 있을 수 있습니다.</p>
            <div data-reveal data-threshold="0.3">
                <p class="at-quote font-serif fade-up delay-1"><i></i><i></i><i></i><i></i><strong>시술 직후의 변화</strong>부터,<br>쌓이는 탄력까지 증명합니다</p>
            </div>
        </div>
    </section>

    <!-- 올타이트를 선택해야 하는 이유 (4 Points) -->
    <section class="at-sec at-bg-cream select-none">
        <div class="at-wrap">
            <div class="at-head" data-reveal data-threshold="0.15">
                <span class="at-eyebrow font-serif fade-up delay-1">4 Points to choose Alltite</span>
                <h2 class="at-title font-serif fade-up delay-2">올타이트를<br><strong>선택해야 하는 이유</strong></h2>
                <div class="at-bar fade-up delay-3"></div>
            </div>
            <div class="at-points" data-reveal data-threshold="0.15">
                <div class="at-point fade-up" style="transition-delay:150ms">
                    <svg class="at-ico" viewBox="0 0 84 84" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18V6h12M66 6h12v12M78 66v12H66M18 78H6V66"/><text x="22" y="52" font-size="26" font-weight="600" fill="currentColor" stroke="none" font-family="inherit">1</text><path d="M24 62c17-1 30-12 34-33"/><path d="M51 32l7-9 6 10"/></svg>
                    <h3>시술 직후<br>즉각 리프팅</h3>
                    <p>받은 날부터 탄탄하게</p>
                </div>
                <div class="at-point fade-up" style="transition-delay:300ms">
                    <svg class="at-ico" viewBox="0 0 84 84" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18V6h12M66 6h12v12M78 66v12H66M18 78H6V66"/><path d="M22 22l10 10M32 25v7h-7M62 22L52 32M52 25v7h7M22 62l10-10M32 59v-7h-7M62 62L52 52M52 59v-7h7"/><path d="M42 34v5M42 45v5M34 42h5M45 42h5" stroke-width="1.4"/></svg>
                    <h3>받을수록<br>쌓이는 탄력</h3>
                    <p>처짐을 늦춰주는<br>항노화 누적 효과</p>
                </div>
                <div class="at-point fade-up" style="transition-delay:450ms">
                    <svg class="at-ico" viewBox="0 0 84 84" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18V6h12M66 6h12v12M78 66v12H66M18 78H6V66"/><path d="M28 40c0-9 6-16 14-16s14 7 14 16c0 10-6 19-14 19s-14-9-14-19z"/><path d="M33 40c2 2 5 2 7 0M45 40c2 2 5 2 7 0"/><path d="M47 47c-2 3-3 5-3 6a3 3 0 0 0 6 0c0-1-1-3-3-6z"/><path d="M22 64L62 22"/></svg>
                    <h3>통증 및 다운타임<br>최소화</h3>
                    <p>쿨링으로 표피 보호,<br>일상 중 부담없는 시술</p>
                </div>
                <div class="at-point fade-up" style="transition-delay:600ms">
                    <svg class="at-ico" viewBox="0 0 84 84" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18V6h12M66 6h12v12M78 66v12H66M18 78H6V66"/><path d="M42 20l18 7v13c0 12-8 21-18 25-10-4-18-13-18-25V27z"/><path d="M42 34v16M34 42h16"/></svg>
                    <h3>볼패임<br>걱정 없는 리프팅</h3>
                    <p>지방 가열은 줄이고,<br>유지인대 집중 가열</p>
                    <small>*진피층-유지인대-SMAS</small>
                </div>
            </div>
        </div>
    </section>

    <!-- 통증 부담 없이 바로 보이는 얼굴선 변화 -->
    <div class="w-full grid grid-cols-1 md:grid-cols-2 select-none" data-reveal>
        <div class="bg-[#6A5445] flex flex-col justify-center items-start p-10 sm:p-16 min-h-[300px] md:min-h-[400px]">
            <span class="text-base sm:text-xl tracking-wider uppercase mb-3 block fade-up delay-1 text-[#CDB8A3]">Alltite · DLTD® Technology</span>
            <h3 class="text-xl sm:text-2xl lg:text-3xl tracking-wider font-serif leading-normal fade-up delay-2 text-[#E9E0D5]">통증 부담 없이<br>바로 보이는 얼굴선 변화</h3>
        </div>
        <div class="relative w-full min-h-[300px] md:min-h-[400px] overflow-hidden bg-stone-100">
            <img src="../../img/alltite/alltite_device.jpg" alt="올타이트 장비" loading="lazy" class="at-obj-device absolute inset-0 w-full h-full object-cover object-center scale-100 hover:scale-103 transition-transform duration-[1.5s] ease-[cubic-bezier(0.25,1,0.5,1)]">
        </div>
    </div>

    <!-- DLTD 한눈에 보기 -->
    <section class="at-sec at-bg-ivory select-none">
        <div class="at-wrap">
            <div class="at-head" data-reveal data-threshold="0.15">
                <span class="at-eyebrow font-serif fade-up delay-1">DLTD® 한눈에 보기</span>
                <h2 class="at-title font-serif fade-up delay-2">기존 고주파와 무엇이 달라서<br><strong>통증은 줄고, 효과는 빨라졌을까요?</strong></h2>
                <div class="at-bar fade-up delay-3"></div>
            </div>
            <div class="at-cmp" data-reveal data-threshold="0.15">
                <div class="at-cmp-card fade-up delay-1">
                    <span class="at-tag">기존 고주파</span>
                    <ul class="at-bul">
                        <li>열이 깊은 층까지 닿지 못함</li>
                        <li>피부 표면에 가해지는 높은 열</li>
                    </ul>
                    <div class="at-diag">
                        <img src="../../img/alltite/alltite_layer_rf.jpg" alt="기존 고주파 가열 범위" width="612" height="336" loading="lazy">
                        <ol>
                            <li style="top:5%">표피</li>
                            <li class="is-on" style="top:20%">진피</li>
                            <li style="top:48%">지방층</li>
                            <li style="top:64%">FSN</li>
                            <li style="top:91%">SMAS</li>
                        </ol>
                    </div>
                </div>
                <div class="at-cmp-card is-on fade-up delay-2">
                    <span class="at-tag is-on">올타이트 DLTD</span>
                    <ul class="at-bul">
                        <li>깊고 강하게 <strong>피부 속부터 전층 가열</strong></li>
                        <li>표면은 보호하여 통증은 줄이고,<br>노화에 중요한 부분 집중 가열</li>
                    </ul>
                    <div class="at-diag">
                        <img src="../../img/alltite/alltite_layer_dltd.jpg" alt="올타이트 DLTD 가열 범위" width="612" height="336" loading="lazy">
                        <ol>
                            <li style="top:5%">표피</li>
                            <li class="is-on" style="top:20%">진피</li>
                            <li style="top:48%">지방층</li>
                            <li class="is-on" style="top:64%">FSN</li>
                            <li class="is-on" style="top:91%">SMAS</li>
                        </ol>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- 특허 단독 기술 Frame Effect -->
    <section class="at-sec at-sec--tight at-bg-ivory select-none">
        <div class="at-wrap">
            <div class="at-split" data-reveal data-threshold="0.15">
                <figure class="at-split-media slide-in-left"><img src="../../img/alltite/alltite_frame.jpg" alt="Frame Effect ㅍ자 가열 - 진피, 유지인대, SMAS" width="860" height="602" loading="lazy"></figure>
                <div class="slide-in-right">
                    <div class="at-head at-head--left">
                        <span class="at-eyebrow font-serif">빠른 효과를 만드는 기술</span>
                        <h2 class="at-title font-serif">특허 단독 기술이 만드는<br><strong>Frame Effect</strong> <span class="at-title-tag">ㅍ자 가열</span></h2>
                        <div class="at-bar"></div>
                        <p class="at-lead">초단파(VHF)를 사용한 가열 시스템은<br>피부 속에서 ㅍ자 모양으로<br>진피(Dermis) · 유지인대(FSN) · 근막층(SMAS)을<br>집중 가열합니다.</p>
                    </div>
                </div>
            </div>
        </div>
        <div data-reveal data-threshold="0.3">
            <p class="at-band at-bg-brown font-serif fade-up delay-1" style="margin-top:5rem">그래서 <strong>통증은 덜고, 효과는 깊게</strong></p>
        </div>
    </section>

    <!-- 얼굴 고민 포인트 -->
    <section class="at-sec at-bg-ivory select-none" style="padding-top:0">
        <div class="at-wrap">
            <div class="at-face" data-reveal data-threshold="0.15">
                <div class="slide-in-left">
                    <div class="at-head at-head--left">
                        <span class="at-eyebrow font-serif">4 Points to choose Alltite</span>
                        <h2 class="at-title font-serif">올타이트를<br><strong>선택해야 하는 이유</strong></h2>
                        <div class="at-bar"></div>
                    </div>
                    <ul class="at-face-list">
                        <li><span>광대 &gt; 턱으로 이어지는<br><em>매끈한 라인 정리</em></span></li>
                        <li><span>앞볼 탄력 저하로<br><em>점차 눈에 띄는 팔자주름</em></span></li>
                        <li><span>노화로 둔탁하고<br><em>커져 보이는 하관 부위</em></span></li>
                        <li><span><em>턱밑살 늘어짐</em>으로<br>체중 증가한 느낌의 인상</span></li>
                    </ul>
                </div>
                <div class="slide-in-right at-face-img">
                    <img src="../../img/alltite/alltite_face.jpg" alt="얼굴 라인 고민 부위" width="1000" height="1000" loading="lazy" class="w-full h-auto block scale-100 hover:scale-103 transition-transform duration-[1.5s] ease-[cubic-bezier(0.25,1,0.5,1)]">
                </div>
            </div>
        </div>
    </section>

    <!-- POINT 1 -->
    <section class="at-sec at-bg-sand select-none" data-reveal data-threshold="0.15">
        <div class="at-wrap">
            <div class="at-pt">
                <div class="slide-in-left at-pt-media">
                    <img src="../../img/alltite/alltite_point1.jpg" alt="시술 직전 · 시술 직후 비교" width="860" height="500" loading="lazy">
                    <div class="at-pair" style="margin:0"><figure><figcaption>시술 직전</figcaption></figure><figure><figcaption>시술 직후</figcaption></figure></div>
                </div>
                <div class="slide-in-right">
                    <p class="at-pt-no font-serif"><b>Point 1</b> Immediate Lifting</p>
                    <h3 class="font-serif">시술 직후 보이는<br>리프팅 &amp; 탄력</h3>
                    <p>열이 닿는 순간 피부 속 조직이 수축해,<br>시술 직후부터 리프팅을 느낄 수 있습니다.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- POINT 2 -->
    <section class="at-sec at-bg-mist select-none" data-reveal data-threshold="0.15">
        <div class="at-wrap">
            <div class="at-pt at-pt--rev">
                <div class="slide-in-right at-pt-media">
                    <div class="at-chart">
                        <div class="at-legend">
                            <span><i style="background:#CDB8A3"></i><b>즉각 효과</b>시술 직후 시작 · 얼굴선 변화</span>
                            <span><i style="background:#6A5445"></i><b>장기 효과</b>콜라겐 재생 · 탄력 변화 · 피부 항노화</span>
                        </div>
                        <svg viewBox="0 0 720 600" role="img" aria-label="올타이트 시술 횟수에 따른 즉각 효과와 장기 효과 그래프">
                            <defs>
                                <linearGradient id="atGradA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CDB8A3" stop-opacity=".85"/><stop offset="1" stop-color="#E9E0D5" stop-opacity=".5"/></linearGradient>
                                <linearGradient id="atGradB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6A5445"/><stop offset="1" stop-color="#A58B74" stop-opacity=".75"/></linearGradient>
                            </defs>
                            <g stroke="#cfc6bd" stroke-dasharray="4 5" stroke-width="1.2"><path d="M187 40V498M375 40V498M560 40V498"/></g>
                            <path d="M187 498L260 323L375 380L395 277L478 212L560 288L587 156L652 91L710 148V498Z" fill="url(#atGradA)" stroke="#A58B74" stroke-width="3" stroke-linejoin="round"/>
                            <path d="M187 498C215 480 238 465 260 458C300 425 340 418 375 404C415 390 435 365 460 352C495 334 535 340 560 330C600 312 612 280 640 268C668 258 690 262 710 262V498Z" fill="url(#atGradB)" stroke="#6A5445" stroke-width="3"/>
                            <path d="M25 30V498H710" fill="none" stroke="#4a4238" stroke-width="3"/>
                            <path d="M367 210L640 58" stroke="#A58B74" stroke-width="2.5" stroke-dasharray="9 7"/>
                            <path d="M628 54l17 1-8 15" fill="none" stroke="#A58B74" stroke-width="2.5"/>
                            <text x="655" y="40" text-anchor="middle" font-size="19" fill="#4a4238">누적효과</text>
                            <path d="M260 262V312" stroke="#A58B74" stroke-width="2"/>
                            <rect x="170" y="186" width="180" height="76" rx="6" fill="#fff" stroke="#A58B74" stroke-width="2.5"/>
                            <text x="260" y="218" text-anchor="middle" font-size="21" font-weight="600" fill="#A58B74">1개월 피크</text>
                            <text x="260" y="246" text-anchor="middle" font-size="18" fill="#4a4238">얼굴선 변화</text>
                            <circle cx="260" cy="323" r="9" fill="#fff" stroke="#A58B74" stroke-width="3"/>
                            <path d="M227 404L260 450" stroke="#6A5445" stroke-width="2"/>
                            <rect x="45" y="364" width="182" height="76" rx="6" fill="#fff" stroke="#6A5445" stroke-width="2.5"/>
                            <text x="136" y="396" text-anchor="middle" font-size="21" font-weight="600" fill="#6A5445">3~4주 후</text>
                            <text x="136" y="424" text-anchor="middle" font-size="18" fill="#4a4238">콜라겐 재생 시작</text>
                            <circle cx="260" cy="458" r="9" fill="#fff" stroke="#6A5445" stroke-width="3"/>
                            <text x="600" y="402" text-anchor="middle" font-size="23" font-weight="600" fill="#fff">쌓이는 탄력</text>
                            <text x="600" y="430" text-anchor="middle" font-size="18" fill="#F5F0EB">콜라겐 누적</text>
                            <g font-size="20" fill="#4a4238" text-anchor="middle" font-weight="500"><text x="187" y="534">1회 시술</text><text x="375" y="534">2회 시술</text><text x="560" y="534">3회 시술</text></g>
                            <text x="710" y="530" text-anchor="end" font-size="16" fill="#808080">시간</text>
                            <path d="M187 552v8H370v-8M380 552v8H560v-8" fill="none" stroke="#b5aca4" stroke-width="1.5"/>
                            <g font-size="16" fill="#808080" text-anchor="middle"><text x="279" y="586">1~3개월 간격</text><text x="470" y="586">1~3개월 간격</text></g>
                        </svg>
                    </div>
                </div>
                <div class="slide-in-left">
                    <p class="at-pt-no font-serif"><b>Point 2</b> Anti-Aging</p>
                    <h3 class="font-serif">받을수록<br>쌓이는 탄력</h3>
                    <p>올타이트는 시술 직후 리프팅에서 끝나지 않습니다.</p>
                    <p>받을때마다 누적되는 콜라겐 재생 효과로,<br><strong>피부가 처지는 노화 속도를 늦춰줍니다.</strong></p>
                </div>
            </div>
        </div>
    </section>

    <!-- POINT 3 -->
    <section class="at-sec at-bg-sand select-none" data-reveal data-threshold="0.15">
        <div class="at-wrap">
            <div class="at-pt">
                <div class="slide-in-left at-pt-media">
                    <img src="../../img/alltite/alltite_handpiece.jpg" alt="올타이트 듀얼쿨링 핸드피스" width="860" height="1008" loading="lazy" class="at-cover" style="aspect-ratio:1/1;object-position:50% 70%">
                </div>
                <div class="slide-in-right">
                    <p class="at-pt-no font-serif"><b>Point 3</b> Minimized Pain</p>
                    <h3 class="font-serif">통증 및 다운타임<br>최소화</h3>
                    <p>ㅍ자 가열로 표면이 과도하게 가열되지 않고,<br>듀얼쿨링 시스템이 피부를 보호합니다.<br>대부분 마취 없이 진행합니다.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- POINT 4 -->
    <section class="at-sec at-bg-mist select-none" data-reveal data-threshold="0.15">
        <div class="at-wrap">
            <div class="at-pt at-pt--rev">
                <div class="slide-in-right">
                    <div class="at-tissue at-chart">
                        <div class="at-tissue-img">
                            <img src="../../img/alltite/alltite_tissue.png" alt="피부층별 선택 가열 - 표피, 진피, 유지인대, SMAS" width="512" height="886" loading="lazy">
                            <i class="at-mk" style="top:2.1%"></i><i class="at-mk" style="top:11.2%"></i><i class="at-mk" style="top:38%"></i><i class="at-mk" style="top:81.9%"></i>
                        </div>
                        <ul class="at-tissue-co">
                            <li style="top:2.1%"><b>표피</b>겉은 보호하고</li>
                            <li style="top:11.2%"><b>진피</b>탄력은 채우고</li>
                            <li style="top:38%"><b>유지인대</b>처진 피부는 올리고,<br>볼륨은 그대로</li>
                            <li style="top:81.9%"><b>SMAS</b>바닥부터 탄탄하게</li>
                        </ul>
                    </div>
                </div>
                <div class="slide-in-left">
                    <p class="at-pt-no font-serif"><b>Point 4</b> Volume-Preserving Lift</p>
                    <h3 class="font-serif">볼패임 걱정 없는<br>리프팅</h3>
                    <p>필요한 층에 선택적으로 가열해,<br>피부 전층 재생이 가능합니다.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- 에너지별 비교 -->
    <section class="at-sec at-bg-ivory select-none">
        <div class="at-wrap at-wrap--sm">
            <div class="at-head" data-reveal data-threshold="0.15">
                <span class="at-eyebrow font-serif fade-up delay-1">에너지별 비교</span>
                <h2 class="at-title font-serif fade-up delay-2">직후+장기 누적 효과까지<br><strong>DLTD® 테크놀로지</strong></h2>
                <div class="at-bar fade-up delay-3"></div>
            </div>
            <div data-reveal data-threshold="0.15">
                <figure class="fade-up delay-1" style="margin:0 auto;max-width:540px"><img src="../../img/alltite/alltite_compare.jpg" alt="기존 고주파 · 초음파 · DLTD 피부층별 에너지 전달 비교" width="720" height="565" loading="lazy" style="width:100%"></figure>
                <table class="at-tbl fade-up delay-2">
                    <caption class="at-sr">기존 고주파, 초음파, 올타이트 DLTD 비교</caption>
                    <thead>
                        <tr><th scope="col">기존 고주파</th><th scope="col">초음파</th><th scope="col" class="is-on">올타이트 DLTD</th></tr>
                    </thead>
                    <tbody>
                        <tr><td>피부 속으로<br>갈수록 열 손실</td><td>점 형태로<br>가열</td><td class="is-on">넓은 면적으로<br>피부 속 가열</td></tr>
                        <tr><td>표면도<br>강하게 가열</td><td>넓은 면적<br>커버 어려움</td><td class="is-on">고주파, 초음파<br>타겟층 동시 가열</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </section>

    <!-- 눈으로 확인한 DLTD Frame Effect -->
    <section class="at-sec at-bg-dark at-on-dark select-none">
        <div class="at-wrap">
            <div class="at-head" data-reveal data-threshold="0.15">
                <span class="at-dark-line fade-up delay-1">통증은 줄이고, 열은 깊게</span>
                <h2 class="at-title font-serif fade-up delay-2" style="margin-top:1.75rem">눈으로 확인한<br><strong>DLTD® Frame Effect</strong></h2>
            </div>
        </div>
        <div data-reveal data-threshold="0.2">
            <figure class="at-figure fade-up delay-1"><img src="../../img/alltite/alltite_thermal.jpg" alt="ex vivo 열 분포 - 진피, 유지인대, SMAS 집중 가열" width="860" height="500" loading="lazy" style="width:100%"></figure>
        </div>
        <div class="at-wrap" data-reveal data-threshold="0.2">
            <p class="at-lead fade-up delay-1" style="text-align:center;margin-top:2.5rem">진피 · 유지인대 · SMAS층은 집중 가열되고<br>지방층의 지방세포는 덜 가열됩니다.</p>
            <div class="at-head fade-up delay-2" style="margin:5rem auto 0">
                <h3 class="at-title font-serif">리프팅 후 <strong>볼꺼짐 걱정은 NO</strong></h3>
                <div class="at-bar"></div>
                <p class="at-lead">올타이트는 탄력을 만드는 층에 열을 모으고,<br>볼륨을 지키는 지방층에는<br>열이 최소화되도록 설계했습니다.</p>
            </div>
            <div class="at-proof fade-up delay-3">
                <p>DLTD® 기술을 적용한 올타이트의<br>피부층별 열 분포를 ex vivo 실험으로 확인했습니다.</p>
                <p>The thermal distribution across skin layers produced<br>by ALLTITE with DLTD® technology<br>was evaluated in an ex vivo study.</p>
            </div>
        </div>
    </section>

    <!-- Q&A -->
    <section class="at-sec at-bg-cream select-none">
        <div class="at-wrap">
            <div class="at-head" data-reveal data-threshold="0.15">
                <span class="at-eyebrow font-serif fade-up delay-1">FAQ</span>
                <h2 class="at-title font-didot fade-up delay-2" style="font-size:2.5rem">Q&amp;A</h2>
                <div class="at-bar fade-up delay-3"></div>
            </div>
            <dl class="at-qa" data-reveal data-threshold="0.1">
                <div class="fade-up delay-1">
                    <dt><span>Q.</span>효과는 얼마나 유지되나요?</dt>
                    <dd>시술 직후 얼굴 라인 변화를 느낄 수 있고,<br>1개월 후부터 콜라겐이 쌓이며 6개월~1년까지<br>누적 효과가 이어집니다. <small>(개인차 있음)</small></dd>
                </div>
                <div class="fade-up delay-2">
                    <dt><span>Q.</span>아프지 않나요?</dt>
                    <dd>피부 속을 집중 가열하는 DLTD 원리와 쿨링 시스템이<br>만나, 표피를 보호하고 통증 부담이 적습니다.<br>대부분 마취 없이 진행합니다.</dd>
                </div>
                <div class="fade-up delay-3">
                    <dt><span>Q.</span>시술 시간과 일상 복귀는요?</dt>
                    <dd>약 20~40분이며 당일 일상 복귀가 가능합니다.<br>세안, 화장은 다음 날부터 권합니다.</dd>
                </div>
                <div class="fade-up delay-4">
                    <dt><span>Q.</span>몇 번, 얼마 간격으로 받나요?</dt>
                    <dd>첫 3회는 1개월 간격으로 받고, 이후 관리 주기는<br>상담을 통해 정하는 걸 권합니다.</dd>
                </div>
            </dl>
        </div>
    </section>

    <!-- 마무리 -->
    <div class="w-full grid grid-cols-1 md:grid-cols-2 select-none" data-reveal>
        <div class="relative w-full min-h-[300px] md:min-h-[400px] overflow-hidden bg-stone-100 at-closing">
            <img src="../../img/alltite/alltite_model02.jpg" alt="올타이트" loading="lazy" class="absolute inset-0 w-full h-full object-cover at-obj-face scale-100 hover:scale-103 transition-transform duration-[1.5s] ease-[cubic-bezier(0.25,1,0.5,1)]">
        </div>
        <div class="bg-[#6A5445] flex flex-col justify-center items-start p-10 sm:p-16 min-h-[300px] md:min-h-[400px]">
            <span class="text-base sm:text-xl tracking-wider uppercase mb-3 block fade-up delay-1 text-[#CDB8A3]">Alltite Lifting</span>
            <h3 class="text-xl sm:text-2xl lg:text-3xl tracking-wider font-serif leading-normal mb-8 fade-up delay-2 text-[#E9E0D5]">처지고 탄력이 부족할 땐,<br>올타이트</h3>
            <div class="at-chips fade-up delay-3"><span>직후 효과부터</span><span>누적 효과까지</span></div>
        </div>
    </div>

</div>
