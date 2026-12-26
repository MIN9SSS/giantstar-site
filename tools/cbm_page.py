# CBM 계산기 페이지 본문 (build_ko.py에서 사용)
CBM_BODY = r'''<style>
  .cbm{max-width:760px;margin:0 auto;display:flex;flex-direction:column;gap:16px}
  .cbm .num,.cbm .v,.cbm .big,.cbm dd,.cbm input{font-variant-numeric:tabular-nums}
  .cbm .panel{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:20px}
  .cbm .lbl{font-size:13px;font-weight:700;color:var(--muted)}
  .cbm .grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
  .cbm .grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:10px}
  .cbm .field{display:flex;flex-direction:column;gap:6px;min-width:0}
  .cbm .field label{font-size:13.5px;color:var(--muted);font-weight:600;margin:0}
  .cbm .check{margin-bottom:0}
  .cbm .field input{width:100%;font:inherit;font-size:18px;font-weight:600;padding:11px 12px;border:1px solid var(--line);border-radius:8px;background:var(--tint);color:var(--ink);min-width:0}
  .cbm .field input::-webkit-outer-spin-button,.cbm .field input::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
  .cbm .field input[type=number]{-moz-appearance:textfield;appearance:textfield}
  .cbm .field input:focus{outline:2px solid var(--navy);outline-offset:1px;border-color:transparent;background:#fff}
  .cbm .unitrow{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;gap:8px;flex-wrap:wrap}
  .cbm .seg{display:inline-flex;border:1px solid var(--line);border-radius:8px;overflow:hidden}
  .cbm .seg button{font:inherit;font-size:14px;border:0;background:#fff;color:var(--muted);padding:9px 16px;cursor:pointer;min-height:40px}
  .cbm .seg button[aria-pressed="true"]{background:var(--navy);color:#fff;font-weight:700}
  .cbm .check{display:flex;align-items:center;gap:10px;margin-top:14px;font-size:14.5px;cursor:pointer;min-height:40px}
  .cbm .check input{width:20px;height:20px;accent-color:var(--navy)}
  .cbm .summary{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden}
  .cbm .summary>div{background:#fff;padding:14px 16px;min-width:0}
  .cbm .summary .v{font-size:22px;font-weight:700;margin-top:2px;overflow-wrap:anywhere;color:var(--ink)}
  .cbm .summary .v small{font-size:13px;font-weight:500;color:var(--muted);margin-left:3px}
  .cbm .summary .hero-v .v{color:var(--signal)}
  .cbm .cards{display:flex;flex-direction:column;gap:12px}
  .cbm .card{background:#fff;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden}
  .cbm .card-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding:12px 18px;background:var(--tint);border-bottom:1px solid var(--line);flex-wrap:wrap}
  .cbm .card-head h3{margin:0;font-size:17px;color:var(--navy)}
  .cbm .card-head span{font-size:13px;color:var(--muted)}
  .cbm .card-body{padding:16px 18px;display:grid;grid-template-columns:auto 1fr;gap:14px 20px;align-items:center}
  .cbm .big{font-size:34px;font-weight:700;line-height:1;color:var(--ink);letter-spacing:-.02em}
  .cbm .big small{font-size:14px;color:var(--muted);font-weight:500;margin-left:4px}
  .cbm .meter{height:10px;border-radius:5px;background:var(--tint);border:1px solid var(--line);overflow:hidden}
  .cbm .meter i{display:block;height:100%;background:var(--navy)}
  .cbm .rows{grid-column:1/-1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 18px;font-size:14px;margin:0}
  .cbm .rows div{display:flex;justify-content:space-between;gap:8px;border-bottom:1px dashed var(--line);padding-bottom:5px;min-width:0}
  .cbm .rows dt{color:var(--muted)} .cbm .rows dd{margin:0;text-align:right;font-weight:600}
  .cbm .need{grid-column:1/-1;display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:14.5px}
  .cbm .pill{display:inline-block;padding:4px 12px;border-radius:99px;font-size:13px;font-weight:700;background:#FBEADF;color:var(--signal)}
  .cbm .pill.ok{background:transparent;border:1px solid #1F7A4D;color:#1F7A4D}
  .cbm .pill.warn{background:transparent;border:1px solid #B26A00;color:#B26A00}
  .cbm .fillstat{font-size:13px;color:var(--muted)}
  .cbm .note{font-size:13.5px;color:var(--muted);line-height:1.75;margin:4px 0 0}
  .cbm .note b{color:var(--ink)}
  .cbm .ask{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;background:var(--navy-deep);color:#fff;border-radius:var(--radius);padding:20px 22px}
  .cbm .ask p{margin:0;font-size:15px;color:rgba(255,255,255,.85)}
  .cbm .ask b{display:block;font-size:17px;color:#fff;margin-bottom:2px}
  @media (max-width:560px){
    .cbm .summary{grid-template-columns:1fr 1fr}
    .cbm .summary .hero-v{grid-column:1/-1}
    .cbm .rows{grid-template-columns:1fr}
    .cbm .big{font-size:30px}
    .cbm .panel{padding:16px}
  }
  @media (prefers-reduced-motion:no-preference){.cbm .meter i{transition:width .25s ease}}
</style>
<section style="padding-top:36px"><div class="shell">
<div class="cbm">
  <div class="panel" aria-label="박스 정보 입력">
    <div class="unitrow">
      <span class="lbl">박스 규격 (1박스 기준)</span>
      <div class="seg" role="group" aria-label="단위">
        <button type="button" id="u-cm" aria-pressed="true">cm</button>
        <button type="button" id="u-mm" aria-pressed="false">mm</button>
      </div>
    </div>
    <div class="grid3">
      <div class="field"><label for="cL">가로 (L)</label><input id="cL" type="number" inputmode="decimal" min="0" step="any" value=""></div>
      <div class="field"><label for="cW">세로 (W)</label><input id="cW" type="number" inputmode="decimal" min="0" step="any" value=""></div>
      <div class="field"><label for="cH">높이 (H)</label><input id="cH" type="number" inputmode="decimal" min="0" step="any" value=""></div>
    </div>
    <div class="grid2">
      <div class="field"><label for="cQ">수량 (CTN)</label><input id="cQ" type="number" inputmode="numeric" min="0" step="1" value=""></div>
      <div class="field"><label for="cKG">박스당 중량 (kg, 선택)</label><input id="cKG" type="number" inputmode="decimal" min="0" step="any" value=""></div>
    </div>
    <label class="check"><input id="noTilt" type="checkbox"> 눕히기 금지 (높이 방향 고정, 상하 표시 화물)</label>
  </div>

  <div class="summary" aria-label="CBM 결과" aria-live="polite">
    <div class="hero-v"><div class="lbl">총 CBM</div><div class="v" id="s-total">–</div></div>
    <div><div class="lbl">1박스 CBM</div><div class="v" id="s-unit">–</div></div>
    <div><div class="lbl">총 중량</div><div class="v" id="s-kg">–</div></div>
  </div>

  <div class="cards" id="cards" aria-label="컨테이너별 적재 수량"></div>

  <div class="ask">
    <div><b>이 물량으로 운임이 궁금하신가요?</b><p>박스 규격과 수량을 남겨주시면 LCL·FCL 중 유리한 방법으로 견적드립니다.</p></div>
    <a class="btn btn-signal" href="/contact/">운임 견적 받기 →</a>
  </div>

  <p class="note">
    <b>계산 방식</b> · CBM = 가로×세로×높이(m) × 수량. 적재 수량은 박스 방향을 바꿔가며 컨테이너 내부 공간에 빈틈없이 넣었을 때의 <b>이론 최대치</b>이며, 남는 공간에는 다른 방향으로 추가 적재해 계산합니다.
    실제 적재는 팔레트, 박스 눌림, 문 쪽 여유, 작업 방식에 따라 보통 이론치의 90~95% 수준입니다.<br>
    <b>내부 치수</b> · 20GP 589×235×239cm / 40GP 1203×235×239cm / 40HQ 1203×235×269cm. 최대 적재중량은 선사·컨테이너별로 다르며 여기서는 20GP 28,000kg, 40GP 26,500kg, 40HQ 26,500kg 기준으로 표시합니다. 국내 도로운송 중량 제한은 별도로 확인하세요.
  </p>
</div>
</div></section>
<script>
(function(){
  const CONT=[
    {name:"20' GP",L:589,W:235,H:239,kg:28000},
    {name:"40' GP",L:1203,W:235,H:239,kg:26500},
    {name:"40' HQ",L:1203,W:235,H:269,kg:26500}
  ];
  const $=id=>document.getElementById(id);
  let unit="cm";
  function orients(l,w,h,noTilt){
    const all=noTilt?[[l,w,h],[w,l,h]]:[[l,w,h],[l,h,w],[w,l,h],[w,h,l],[h,l,w],[h,w,l]];
    const seen=new Set();return all.filter(o=>{const k=o.join("x");if(seen.has(k))return false;seen.add(k);return true;});
  }
  function fit(Lc,Wc,Hc,os,depth,memo){
    if(Lc<=0||Wc<=0||Hc<=0)return 0;
    const key=Lc.toFixed(2)+"|"+Wc.toFixed(2)+"|"+Hc.toFixed(2)+"|"+depth;
    if(memo.has(key))return memo.get(key);
    let best=0;
    for(const o of os){
      const nL=Math.floor(Lc/o[0]+1e-9),nW=Math.floor(Wc/o[1]+1e-9),nH=Math.floor(Hc/o[2]+1e-9);
      if(!nL||!nW||!nH)continue;
      let t=nL*nW*nH;
      if(depth>0){
        t+=fit(Lc-nL*o[0],Wc,Hc,os,depth-1,memo);
        t+=fit(nL*o[0],Wc-nW*o[1],Hc,os,depth-1,memo);
        t+=fit(nL*o[0],nW*o[1],Hc-nH*o[2],os,depth-1,memo);
      }
      if(t>best)best=t;
    }
    memo.set(key,best);return best;
  }
  const fmt=(n,d=0)=>n.toLocaleString("ko-KR",{minimumFractionDigits:d,maximumFractionDigits:d});
  const val=id=>{const v=parseFloat($(id).value);return isFinite(v)&&v>0?v:0;};
  function card(c,body){
    return `<article class="card"><div class="card-head"><h3>${c.name}</h3><span class="num">내부 ${c.L}×${c.W}×${c.H}cm</span></div><div class="card-body">${body}</div></article>`;
  }
  function render(){
    const k=unit==="mm"?0.1:1;
    const l=val("cL")*k,w=val("cW")*k,h=val("cH")*k,q=Math.floor(val("cQ")),kg=val("cKG");
    const noTilt=$("noTilt").checked;
    const unitCbm=l*w*h/1e6,total=unitCbm*q;
    $("s-unit").innerHTML=unitCbm?fmt(unitCbm,4)+"<small>m³</small>":"–";
    $("s-total").innerHTML=unitCbm&&q?fmt(total,3)+"<small>m³</small>":"–";
    $("s-kg").innerHTML=kg&&q?fmt(kg*q,1)+"<small>kg</small>":"–";
    $("cards").innerHTML=CONT.map(c=>{
      if(!unitCbm)return card(c,"<div class='need'>박스 가로·세로·높이를 입력하세요.</div>");
      const os=orients(l,w,h,noTilt);
      const geo=fit(c.L,c.W,c.H,os,2,new Map());
      const byKg=kg?Math.floor(c.kg/kg):Infinity;
      const maxN=Math.min(geo,byKg);
      const capCbm=c.L*c.W*c.H/1e6;
      const fillPct=geo?geo*unitCbm/capCbm*100:0;
      const practical=Math.floor(geo*0.92);
      let need="";
      if(maxN===0){need="<span class='pill warn'>박스가 컨테이너에 들어가지 않음</span>";}
      else if(q){
        const n=Math.ceil(q/maxN),pct=q/maxN*100;
        need=n===1?`<span class='pill ok'>1대로 적재 가능</span><span class='fillstat'>최대치 대비 ${fmt(pct,0)}% 사용</span>`
                  :`<span class='pill'>${n}대 필요</span><span class='fillstat'>마지막 1대 ${fmt(q-(n-1)*maxN)} CTN</span>`;
      }
      const kgNote=(kg&&byKg<geo)?`<span class='pill warn'>중량 제한 우선 (${fmt(byKg)} CTN)</span>`:"";
      return card(c,`
        <div class="big">${fmt(maxN)}<small>CTN</small></div>
        <div><div class="meter" aria-hidden="true"><i style="width:${Math.min(fillPct,100).toFixed(1)}%"></i></div>
          <div class="fillstat" style="margin-top:4px">공간 적재율 ${fmt(fillPct,1)}% · ${fmt(geo*unitCbm,2)} / ${fmt(capCbm,1)} m³</div></div>
        <dl class="rows">
          <div><dt>이론 최대 (공간)</dt><dd>${fmt(geo)} CTN</dd></div>
          <div><dt>실무 예상 (~92%)</dt><dd>${fmt(practical)} CTN</dd></div>
          <div><dt>중량 기준 최대</dt><dd>${kg?fmt(byKg)+" CTN":"중량 미입력"}</dd></div>
          <div><dt>만재 시 중량</dt><dd>${kg?fmt(maxN*kg,0)+" kg":"–"}</dd></div>
        </dl>
        <div class="need">${need}${kgNote}</div>`);
    }).join("");
  }
  function setUnit(u){
    if(u===unit)return;
    const f=u==="mm"?10:0.1;
    ["cL","cW","cH"].forEach(id=>{const v=parseFloat($(id).value);if(isFinite(v))$(id).value=+(v*f).toFixed(2);});
    unit=u;$("u-cm").setAttribute("aria-pressed",u==="cm");$("u-mm").setAttribute("aria-pressed",u==="mm");render();
  }
  $("u-cm").addEventListener("click",()=>setUnit("cm"));
  $("u-mm").addEventListener("click",()=>setUnit("mm"));
  ["cL","cW","cH","cQ","cKG"].forEach(id=>$(id).addEventListener("input",render));
  $("noTilt").addEventListener("change",render);
  render();
})();
</script>
'''
