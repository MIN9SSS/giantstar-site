# -*- coding: utf-8 -*-
"""한국어 index.html 로부터 영어(en/index.html)·중국어(zh/index.html) 페이지를 만든다."""
import re, sys, os

SRC = sys.argv[1]  # repo root
ko = open(os.path.join(SRC, 'tools', 'ko-source.html'), encoding='utf-8').read()  # 한국어 한 페이지 원본 (영어·중국어 생성용)

# ---------------------------------------------------------------
# 1) 번역표: (한국어, English, 中文)
# ---------------------------------------------------------------
T = [
('서비스','Services','服务项目'),
('진행 절차','Process','业务流程'),
('강점','Why Us','我们的优势'),
('회사소개','About','公司简介'),
('네트워크','Network','服务网络'),
('견적 문의','Get a Quote','询价'),
('무료 운임 견적 받기 →','Get a Free Freight Quote →','免费获取运费报价 →'),
('서비스 살펴보기','Explore Services','了解服务'),
('AEO 주선업 부문 A등급 공인','Korea Customs AEO Certified (Grade A, Forwarder)','韩国海关AEO认证（货运代理A级）'),
('주요 상담 구간','Main Trade Lanes','主要服务航线'),
('상담 기준','Inquiry basis','咨询为准'),
('광저우 → 인천','Guangzhou → Incheon','广州 → 仁川'),
('상담','Ask','咨询'),
('이우 → 인천','Yiwu → Incheon','义乌 → 仁川'),
('소량·유통화물','Small lots · Retail cargo','小批量·贸易货'),
('위해 → 인천','Weihai → Incheon','威海 → 仁川'),
('해상 운송','Ocean freight','海运'),
('중국 주요 도시 → 한국','Major Chinese cities → Korea','中国主要城市 → 韩国'),
('픽업·수출통관','Pickup · Export customs','提货·出口报关'),
('인천공항 ↔ 중국','Incheon Airport ↔ China','仁川机场 ↔ 中国'),
('항공 운송','Air freight','空运'),
('한국 → 베트남','Korea → Vietnam','韩国 → 越南'),
('수출 FCL / LCL','Export FCL / LCL','出口整箱 / 拼箱'),
('한국 → 전세계','Korea → Worldwide','韩国 → 全球'),
('수출 포워딩','Export forwarding','出口货代'),
('* 실제 소요일과 운임은 선사·항공사 스케줄, 통관 상황, 화물 조건에 따라 달라집니다. 구간별 상세 스케줄은 문의 시 안내드립니다.',
 '* Actual transit times and rates vary with carrier schedules, customs status and cargo conditions. Detailed schedules are provided on inquiry.',
 '* 实际时效和运费因船公司/航空公司船期、清关情况及货物条件而异，详细船期请咨询。'),
('회사 설립','Founded','公司成立'),
('국제물류주선업 운영','International freight forwarder','国际货运代理'),
('관세청 공인','Korea Customs certified','韩国海关认证'),
('주선업 부문 A등급','Forwarder, Grade A','货代A级'),
('3곳','3','3家'),
('중국 직영지사','Branches in China','中国直营分公司'),
('광저우·이우·위해','Guangzhou · Yiwu · Weihai','广州·义乌·威海'),
('수입·수출','Import & Export','进口·出口'),
('양방향 포워딩','Two-way forwarding','双向货代'),
('중국 수입 · 베트남·전세계 수출','China imports · Vietnam & global exports','中国进口 · 越南及全球出口'),
('수출입 전 과정을 하나의 창구에서','The whole import/export chain, one point of contact','进出口全流程，一站式服务'),
('중국 출고, 해외 수출, 국제운송, 통관, 창고, 배차를 각각 관리하지 마세요. 거성해운항공이 수입과 수출 모두 한 창구에서 연결해 드립니다.',
 'Stop juggling China pickups, overseas exports, international transport, customs, warehousing and trucking separately. GIANT STAR connects imports and exports through one point of contact.',
 '不必分别对接中国提货、海外出口、国际运输、清关、仓储和派车。GIANT STAR 为您一站式连接进口与出口。'),
('FCL 컨테이너 운송','FCL Container Shipping','整箱（FCL）运输'),
('20FT·40FT·40HQ 단독 컨테이너 선적을 화물 특성, 납기, 예산에 맞춰 수배합니다. 중국 현지 출고부터 국내 반입까지 담당자가 흐름을 관리합니다.',
 'We arrange 20FT, 40FT and 40HQ full containers to fit your cargo, deadline and budget, with one coordinator managing everything from pickup in China to delivery in Korea.',
 '根据货物特性、交期和预算安排20GP/40GP/40HQ整箱出运，从中国出货到韩国进口由专人全程跟进。'),
('한중 주요 항로 컨테이너 운송','Container service on key China–Korea lanes','中韩主要航线集装箱运输'),
('선적 스케줄·부대비 안내','Sailing schedules & local charges','船期及杂费说明'),
('공장 픽업·내륙 운송 연계','Factory pickup & inland trucking','工厂提货·内陆运输衔接'),
('LCL 혼적 운송','LCL Consolidation','拼箱（LCL）运输'),
('소량 화물도 혼적 운송으로 합리적인 비용에 진행합니다. 이커머스·유통업체의 다품종 소량 수입에 맞춰 창고 입고와 검수까지 연결합니다.',
 'Ship small volumes cost-effectively through consolidation, tailored to multi-SKU, small-lot imports for e-commerce and retail businesses, including warehouse receiving.',
 '小批量货物也可通过拼箱以合理成本出运，适合电商和贸易商多品种小批量进口，并衔接仓库入库。'),
('소량·다품종 화물 대응','Small, multi-SKU shipments','小批量·多品种货物'),
('CBM 기준 견적 안내','Quotes by CBM','按CBM报价'),
('창고 입고·검수 연계','Warehouse receiving','仓库入库衔接'),
('항공 특송 · 긴급 운송','Air Express · Urgent Cargo','空运快件 · 紧急运输'),
('샘플, 고가 부품, 시즌 상품처럼 납기가 중요한 화물은 항공 운송으로 빠르게 처리합니다. 해상 운송과 비교해 비용과 리드타임을 함께 검토합니다.',
 'Samples, high-value parts and seasonal goods move fast by air. We compare cost and lead time against ocean freight so you can choose.',
 '针对样品、高价值零件、应季商品等对交期要求较高的货物，可优先通过空运快速处理，同时与海运对比成本及运输时效。'),
('긴급 화물 운송 상담','Urgent cargo consultation','紧急货物咨询'),
('해상·항공 비용 비교','Ocean vs. air cost comparison','海运·空运成本对比'),
('Door-to-Door 특송 연계','Door-to-door express','门到门快件衔接'),
('전세계 수출 포워딩','Worldwide Export Forwarding','全球出口货代'),
('한국에서 해외로 나가는 화물을 FCL·LCL·항공으로 수배합니다. 수출 통관, 내륙 픽업, 선적 서류까지 한 번에 진행해 수출 담당자의 업무를 줄여 드립니다.',
 'We arrange FCL, LCL and air shipments from Korea to anywhere in the world, handling export customs, inland pickup and shipping documents in one go.',
 '安排从韩国发往全球的整箱、拼箱及空运货物，一并办理出口报关、内陆提货和单证，减轻出口负责人工作量。'),
('전세계 FCL·LCL 수출','FCL/LCL exports worldwide','全球整箱·拼箱出口'),
('수출 통관·선적 서류 대행','Export customs & documents','出口报关·单证代办'),
('공장 픽업·CFS 반입 연계','Factory pickup & CFS delivery','工厂提货·CFS进仓'),
('베트남 수출','Exports to Vietnam','越南出口'),
('한국-베트남 구간 수출 화물을 정기적으로 진행하고 있습니다. 원자재·부자재·완제품 등 화물 조건에 맞춰 선적 스케줄과 운임을 안내합니다.',
 'We regularly handle export cargo on the Korea–Vietnam lane, offering schedules and rates for raw materials, components and finished goods.',
 '常年承运韩国—越南航线出口货物，根据原材料、辅料、成品等货物条件提供船期和运价。'),
('한국 → 베트남 FCL·LCL','Korea → Vietnam FCL/LCL','韩国 → 越南 整箱·拼箱'),
('선적 스케줄·운임 안내','Schedules & rates','船期·运价'),
('현지 도착 후 일정 공유','Arrival updates at destination','到港后进度通知'),
('중국 수출대행 · FTA 원산지증명','China Export Agency · FTA Certificate of Origin','中国代理出口 · FTA原产地证'),
('공장에 수출 등록(수출권)이 없어도 당사 진출구(수출입) 명의로 중국 수출을 대행합니다. 한-중 FTA 원산지증명서도 발급해 한국 수입 시 협정관세 적용을 지원합니다.',
 'Even if the factory has no export licence, we can act as exporter of record in China under our own import/export rights, and issue Korea–China FTA certificates of origin so you get preferential duty rates in Korea.',
 '工厂没有进出口权也没关系，我司可用自有进出口权代理中国出口报关，并出具中韩FTA原产地证，帮助客户在韩国进口时享受协定税率。'),
('당사 명의 수출 신고·대금 지급 대행','Export declaration & factory payment in our name','以我司名义报关及代付货款'),
('공장 계약서·发票 별도 불필요','No factory contract or fapiao needed','无需工厂合同或发票'),
('한-중 FTA 원산지증명서 발급','Korea–China FTA certificate of origin','出具中韩FTA原产地证'),
('수출입 통관 대행','Import & Export Customs Clearance','进出口清关代理'),
('수출입 통관 업무를 관세사 협업망과 함께 진행합니다. HS코드, 수입요건, FTA 원산지 서류 등 실무 리스크를 선적 전에 점검합니다.',
 'We handle import and export clearance with our partner customs brokers, checking HS codes, import requirements and FTA origin documents before shipment.',
 '与合作报关行共同办理进出口清关，在出运前检查HS编码、进口要件、FTA原产地文件等风险。'),
('HS코드·요건 사전 확인','HS code & requirement checks','HS编码·要件预审'),
('관세사 협업 통관 진행','Clearance with licensed brokers','合作报关行清关'),
('서류 오류 사전 검토','Document error checks','单证预审'),
('내륙운송 · 배송','Inland Transport · Delivery','内陆运输 · 配送'),
('항만·공항 반출부터 보관 창고, 납품처까지 국내 구간을 연결합니다. 인천항 CY, 창고, 운송사 협업으로 실무 절차를 간소화합니다.',
 'We cover the domestic leg from port or airport release to warehouses and consignees, working with Incheon port CYs, warehouses and trucking partners.',
 '衔接从港口·机场提货到仓库、收货地的韩国国内段，与仁川港堆场、仓库和运输公司合作简化流程。'),
('인천항 CY·창고 협업','Incheon CY & warehouse network','仁川港堆场·仓库合作'),
('상하차 작업 조율','Loading/unloading coordination','装卸协调'),
('납품처 직배송 가능','Direct delivery to consignee','可直送收货地'),
('보관 · 유통가공','Storage · Value-added Services','仓储 · 流通加工'),
('라벨링, 재포장, 소분 출고 등 유통업체가 필요한 창고 작업을 지원합니다. 중국 출고 단계부터 국내 입고까지 작업 흐름을 정리합니다.',
 'Labelling, repacking and split shipments for distributors, organised from dispatch in China through to receiving in Korea.',
 '提供贴标、重新包装、分拆出库等贸易商所需的仓库作业，从中国出货到韩国入库理顺作业流程。'),
('보세·일반창고 연계','Bonded & general warehouses','保税·普通仓库'),
('라벨링·재포장 작업','Labelling & repacking','贴标·重新包装'),
('유통업체 입고 프로세스 지원','Retail receiving support','配合流通企业入库流程'),
('전자상거래 셀러 물류','E-commerce Seller Logistics','跨境电商卖家物流'),
('소형화물, 샘플·테스트 물량처럼 반복 출고가 필요한 셀러 화물을 중국 집하부터 국내 입고까지 연결합니다.',
 'For sellers shipping small parcels, samples and test lots repeatedly, we connect consolidation in China with receiving in Korea.',
 '针对小件、样品、试单等需要反复出货的卖家货物，衔接中国集货到韩国入库。'),
('소형·다품종 화물 대응','Small, multi-SKU cargo','小件·多品种货物'),
('중국 집하·합배송 상담','Consolidation in China','中国集货·合并发货'),
('보관·출고·반품 흐름 정리','Storage, fulfilment & returns','仓储·出库·退货流程'),
('관세 · 원산지 리스크 상담','Duty & Origin Risk Advisory','关税 · 原产地风险咨询'),
('HS코드, 수입요건, 원산지 서류, FTA 적용 가능성처럼 통관 지연과 추가 비용으로 이어질 수 있는 요소를 선적 전에 점검합니다.',
 'We review HS codes, import requirements, origin documents and FTA eligibility before shipment, so delays and extra costs are avoided.',
 '出运前检查HS编码、进口要件、原产地文件、FTA适用可能性等可能导致清关延误和额外费用的因素。'),
('HS코드·관세 사전 검토','HS code & duty review','HS编码·关税预审'),
('원산지·FTA 서류 확인','Origin & FTA document checks','原产地·FTA文件确认'),
('품목별 수입요건 상담','Import requirements by product','按品类咨询进口要件'),
('적하보험 · 클레임 지원','Cargo Insurance · Claims','货物保险 · 理赔协助'),
('파손·분실 위험이 있는 화물은 선적 전 적하보험 가입 여부를 함께 검토합니다. 사고 발생 시 사진, 검정, 서류 준비까지 담당자가 안내합니다.',
 'For cargo at risk of damage or loss, we review cargo insurance before shipment. If something happens, we guide you through photos, surveys and claim documents.',
 '对于有破损、丢失风险的货物，出运前一同评估是否投保货运险。发生事故时协助准备照片、检验及索赔文件。'),
('화물 특성별 보험 상담','Insurance by cargo type','按货物特性咨询保险'),
('파손·분실 클레임 안내','Damage/loss claim guidance','破损·丢失索赔指导'),
('검정·증빙 서류 준비 지원','Survey & evidence support','检验·证明文件准备'),
('문의부터 정산까지, 5단계로 진행됩니다','From inquiry to settlement in 5 steps','从询价到结算，全程5步'),
('각 단계마다 누가, 언제, 무엇을 하는지 명확히 공유합니다. 진행 상황을 확인하려고 전화를 돌릴 필요가 없습니다.',
 'At every step we tell you who is doing what and when, so you never have to chase for status updates.',
 '每个环节的责任人、节点与时间线透明同步，无需电话追问进度。'),
('견적 문의 접수','Inquiry received','提交询价'),
('품목, 구간, 물량, 희망 선적일을 알려주시면 담당 포워더가 배정됩니다.','Tell us the product, lane, volume and target shipping date, and a dedicated forwarder is assigned.','告知品名、航线、货量和预计出运日期，即为您指派专属货代。'),
('소요 시간 · 즉시','Time · Immediate','时效 · 即时'),
('운임 견적 · 스케줄 회신','Quote & schedule','报价·船期回复'),
('선사 운임, 부대비용, 통관 예상 비용을 한 장의 견적서로 정리해 회신합니다.','Freight, local charges and estimated customs costs on a single quotation.','将运费、杂费和预计清关费用整理在一张报价单上回复。'),
('소요 시간 · 24시간 이내','Time · Within 24 hours','时效 · 24小时内'),
('부킹 및 선적 서류 준비','Booking & documents','订舱·单证准备'),
('부킹 확정 후 B/L, 패킹리스트, 인보이스 등 서류를 검토하고 오류를 사전에 잡습니다.','After booking we review the B/L, packing list and invoice to catch errors in advance.','订舱确认后审核提单、装箱单、发票等单证，提前纠正错误。'),
('선적 5~7일 전','5–7 days before sailing','开船前5~7天'),
('운송 · 통관 진행','Transport & clearance','运输·清关'),
('출항부터 입항, 통관, 반출까지 단계별 상태를 이메일과 메신저로 공유합니다.','Departure, arrival, clearance and release are updated step by step by email and messenger.','从开船、到港、清关到提货，各阶段状态通过邮件和即时通讯分享。'),
('실시간 상태 공유','Real-time updates','实时进度共享'),
('내륙 배송 및 정산','Delivery & settlement','内陆配送·结算'),
('창고 입고 확인 후 실비 기준 정산서를 발행합니다. 추가 비용은 사전 협의 없이 청구하지 않습니다.','After delivery is confirmed we issue a statement at actual cost. No extra charges without prior agreement.','确认入库后按实际费用出具结算单，未经事先协商不收取额外费用。'),
('입고 후 3영업일','Within 3 business days','入库后3个工作日'),
('국제운송은 운임만으로 끝나지 않습니다. 선적 전 서류, 현지 픽업, 통관, 국내 반입까지 끊기지 않는 관리가 중요합니다.',
 'International shipping is about more than the freight rate. What matters is seamless control of documents, pickup, customs and final delivery.',
 '国际运输，绝非“报完运费就结束”。从单证准备、当地提货、清关到最终派送，全程无缝衔接的管理才是核心。'),
('설립','Founded','成立'),
('2006년','2006','2006年'),
('공인','Certified','认证'),
('AEO 공인 기반의 신뢰','Trust backed by AEO','AEO认证带来的信赖'),
('관세청 수출입안전관리 우수업체(AEO) 주선업 부문 공인 이력을 바탕으로 법규 준수와 안정적인 국제운송 프로세스를 중시합니다.',
 'As a Korea Customs Authorized Economic Operator (AEO) in the forwarder category, we put compliance and reliable processes first.',
 '作为韩国海关认证的AEO（货代类）企业，我们重视合规与稳定的国际运输流程。'),
('전담 담당자 1:1 배정','A dedicated coordinator','一对一专属负责人'),
('첫 문의부터 선적, 통관, 정산까지 같은 흐름으로 관리합니다. 화주는 매번 다른 담당자에게 히스토리를 다시 설명할 필요가 없습니다.',
 'The same person follows your shipment from first inquiry to settlement, so you never have to explain the history twice.',
 '从首次询价到出运、清关、结算由同一人负责，无需反复向不同人员说明情况。'),
('통관·운송 리스크 사전 점검','Risks checked up front','提前排查清关·运输风险'),
('서류 불일치, 수입요건, 검사 지정 등 지연 요인을 선적 전부터 확인합니다. 문제가 생기면 가능한 대안을 빠르게 안내합니다.',
 'Document mismatches, import requirements and inspection risks are checked before shipment, and if issues arise we offer alternatives quickly.',
 '出运前确认单证不符、进口要件、查验等延误因素，出现问题时迅速提供替代方案。'),
('중국 직영지사 + 수출 네트워크','China branches + export network','中国直营分公司 + 出口网络'),
('광저우, 이우, 위해 직영지사로 중국 현지 픽업부터 한국 반입까지 조율하고, 베트남·전세계 수출까지 같은 창구에서 진행합니다.',
 'Our Guangzhou, Yiwu and Weihai branches coordinate everything from pickup in China to arrival in Korea, and exports to Vietnam and the world run through the same desk.',
 '广州、义乌、威海直营分公司协调从中国提货到韩国进口的全过程，越南及全球出口也由同一窗口办理。'),
('거성해운항공(주)는 인천 송도 본사와 중국 3개 직영지사를 기반으로 수입·수출 화물의 국제운송과 통관을 함께 관리합니다.',
 'From our head office in Songdo, Incheon and three branches in China, GIANT STAR manages international transport and customs for both imports and exports.',
 'GIANT STAR 以仁川松岛总部和中国3家直营分公司为基础，统一管理进出口货物的国际运输与清关。'),
('회사명','Company','公司名称'),
('주요 사업','Business','主营业务'),
('복합운송주선업(국제물류주선), 통관 대리, 무역업','International freight forwarding, customs agency, trading','国际货运代理、清关代理、贸易'),
('인원','Staff','人员'),
('본사 12명 · 중국 지사 9명','12 at HQ · 9 in China','总部12人 · 中国分公司9人'),
('인증','Certification','认证'),
('관세청 AEO 화물운송주선업 A등급 (2023.08.01 ~ 2028.07.31)','Korea Customs AEO, Forwarder Grade A (2023.08.01 – 2028.07.31)','韩国海关AEO 货运代理A级（2023.08.01 ~ 2028.07.31）'),
('거성해운항공(주) 설립','Company founded','公司成立'),
('복합운송주선업 등록','Registered as international freight forwarder','注册国际货运代理业'),
('중국 광저우 사무소 개설','Guangzhou office opened','广州办事处成立'),
('중국 이우 사무소 개설','Yiwu office opened','义乌办事处成立'),
('중국 위해 사무소 개설','Weihai office opened','威海办事处成立'),
('관세청 AEO 화물운송주선업 A등급 공인','Korea Customs AEO certification (Forwarder, Grade A)','获韩国海关AEO货运代理A级认证'),
('인천 본사 · 중국 직영지사 · 수출 네트워크','Incheon HQ · China branches · Export network','仁川总部 · 中国直营分公司 · 出口网络'),
('인천 본사에서 국제운송·통관과 수출 업무를 관리하고, 중국 광저우·이우·위해 직영지사를 통해 현지 픽업부터 한국 반입까지 연결합니다.',
 'Our Incheon head office manages international transport, customs and exports, while our Guangzhou, Yiwu and Weihai branches connect local pickup with arrival in Korea.',
 '仁川总部负责国际运输、清关和出口业务，通过广州、义乌、威海直营分公司衔接当地提货至韩国进口。'),
('우리 구간 상담받기 →','Ask about your lane →','咨询您的航线 →'),
('인천 본사','Incheon Head Office','仁川总部'),
('영업 · 견적 · 수입화물 진행','Sales · Quotes · Import operations','销售 · 报价 · 进口操作'),
('광저우 직영지사','Guangzhou Branch','广州分公司'),
('광동성 지역 화물 관리','Guangdong cargo management','广东地区货物管理'),
('광저우·광동성 출고 화물 LCL·FCL 진행','LCL & FCL from Guangzhou and Guangdong','广州·广东出货拼箱·整箱'),
('이우 직영지사','Yiwu Branch','义乌分公司'),
('소형·유통화물 집하','Small & retail cargo consolidation','小件·贸易货集货'),
('이우 시장·이커머스 화물 대응','Yiwu market & e-commerce cargo','义乌市场·电商货物'),
('위해 직영지사','Weihai Branch','威海分公司'),
('한중 해상운송 연계','China–Korea ocean link','中韩海运衔接'),
('위해·인천 구간 물류 상담','Weihai–Incheon logistics','威海—仁川航线物流'),
('수출 데스크','Export Desk','出口部'),
('한국발 전세계 수출','Exports from Korea worldwide','韩国发往全球出口'),
('인천 본사에서 FCL·LCL·해운&amp;항공 수출 진행','FCL, LCL, ocean &amp; air exports from Incheon HQ','仁川总部办理整箱·拼箱·海运及空运出口'),
('자주 묻는 질문','Frequently Asked Questions','常见问题'),
('여기에 없는 내용은 문의 폼이나 전화로 알려주세요. 실무 담당자가 직접 답변드립니다.','Can’t find your answer? Send us the form or an email, and a forwarder will reply directly.','如未找到答案，请通过询价表或邮件联系，由业务人员直接答复。'),
('견적을 받으려면 어떤 정보가 필요한가요?','What information do you need for a quote?','获取报价需要哪些信息？'),
('품목(HS코드가 있으면 더 좋습니다), 출발지와 도착지, 중량 및 부피(CBM), 희망 선적일, 인코텀즈 조건 다섯 가지면 충분합니다. 정확한 정보가 없어도 대략적인 조건만 알려주시면 예상 범위로 먼저 안내드립니다.',
 'Five things are enough: the product (HS code if you have it), origin and destination, weight and volume (CBM), target shipping date, and Incoterms. Even rough details let us give you an estimated range first.',
 '提供以下五项即可：品名（有HS编码更好）、起运地和目的地、重量及体积（CBM）、预计出运日期、贸易条款（Incoterms）。即使信息不完整，也可先按大致条件给出预估范围。'),
('중국 공장에 수출 등록(수출권)이 없어도 수입할 수 있나요?','Can we import if the Chinese factory has no export licence?','中国工厂没有出口权，也能进口吗？'),
('가능합니다. 당사 진출구(수출입) 명의로 중국 수출 신고를 대행하고, 고객님이 당사 명의로 송금하시면 당사가 공장에 대금을 지급합니다. 공장 측 계약서나 发票는 별도로 필요하지 않으며, 별도 송금수수료 없이 현지 은행수수료만 청구됩니다.',
 'Yes. We file the Chinese export declaration under our own import/export rights; you remit payment to us and we pay the factory. No factory contract or fapiao is required, and only local bank fees apply, with no extra remittance fee.',
 '可以。我司以自有进出口权代理中国出口报关，客户汇款至我司后由我司向工厂付款。无需工厂合同或发票，不另收汇款手续费，仅收取当地银行手续费。'),
('한-중 FTA 원산지증명서도 발급되나요?','Can you issue a Korea–China FTA certificate of origin?','可以出具中韩FTA原产地证吗？'),
('네. 당사 명의 수출 건도 한-중 FTA 원산지증명서를 발급해 드리며, 한국 수입 통관 시 협정관세 적용에 사용할 수 있습니다.',
 'Yes. Shipments exported under our name can also receive a Korea–China FTA certificate of origin, which can be used for preferential duty when clearing in Korea.',
 '可以。以我司名义出口的货物也可出具中韩FTA原产地证，用于韩国进口清关时享受协定税率。'),
('베트남이나 다른 나라로 수출도 가능한가요?','Do you handle exports to Vietnam and other countries?','可以出口到越南或其他国家吗？'),
('가능합니다. 베트남 수출을 비롯해 전세계 FCL·LCL·항공 수출을 진행합니다. 품목, 출고지, 도착 국가·항구, 물량, 희망 선적일을 알려주시면 운임과 스케줄을 안내드립니다.',
 'Yes. Besides Vietnam, we handle FCL, LCL and air exports worldwide. Send us the product, pickup location, destination country/port, volume and target date for rates and schedules.',
 '可以。除越南外，我们办理全球整箱、拼箱及空运出口。请告知品名、出货地、目的国家/港口、货量和预计日期，我们将提供运价和船期。'),
('처음 수입을 진행하는데 무엇부터 준비해야 하나요?','We are importing into Korea for the first time. What do we need?','第一次进口到韩国，需要准备什么？'),
('사업자등록증과 통관고유부호만 있으면 시작할 수 있습니다. 이후 수입요건 대상 품목인지, 관세율과 부가세는 얼마인지, 인증이 필요한지 담당자가 함께 확인해 드립니다. 첫 건은 서류 작성 방법까지 안내합니다.',
 'A Korean business registration and a customs clearance code (PCCC) are enough to start. We then check together whether import requirements apply, what the duty and VAT rates are, and whether certification is needed. For your first shipment we walk you through the paperwork.',
 '只需韩国营业执照和通关固有编码即可开始。之后由负责人确认是否属于进口要件品目、关税和增值税税率以及是否需要认证。首票货物会指导单证填写方法。'),
('LCL 소량 화물도 진행 가능한가요?','Do you handle small LCL shipments?','小批量拼箱货可以做吗？'),
('가능합니다. 1CBM 미만 소량 화물도 정기 콘솔 스케줄로 처리합니다. 다만 부피가 매우 작은 경우 항공 특송이 총비용 기준으로 유리할 수 있어, 두 가지 방식을 비교한 견적을 함께 드립니다.',
 'Yes. Even shipments under 1 CBM go on regular consolidation sailings. For very small volumes air express can be cheaper overall, so we quote both options for comparison.',
 '可以。不足1CBM的小货也可按固定拼箱船期出运。体积很小时空运快件总成本可能更低，我们会同时提供两种方案的报价对比。'),
('중국 출고 소형 화물도 상담 가능한가요?','Can you help with small parcels shipped from China?','中国发出的小件货物也可以咨询吗？'),
('가능합니다. 중국 출고 화물은 판매처, 중국 출고지, 상품 수량, 포장 상태, 국내 입고 희망지를 기준으로 집하·운송·통관 방식을 정리합니다. 광저우·이우·위해 네트워크를 활용해 소량 테스트 물량부터 반복 수입 물량까지 상담합니다.',
 'Yes. Based on the seller, pickup location in China, quantity, packing and delivery address in Korea, we plan consolidation, transport and clearance. Using our Guangzhou, Yiwu and Weihai network we handle everything from test lots to repeat imports.',
 '可以。我们根据卖家、中国出货地、数量、包装状态和韩国收货地安排集货、运输和清关方式。依托广州、义乌、威海网络，从小批量试单到长期进口均可承接。'),
('전자상거래 셀러는 어떤 정보를 준비하면 좋나요?','What should e-commerce sellers prepare?','跨境电商卖家需要准备哪些信息？'),
('상품 링크 또는 품목명, 예상 수량, 박스 수와 중량, 출고 지역, 국내 입고지, 판매 플랫폼 일정을 알려주시면 됩니다. 반복 판매 상품은 보관·출고·반품 처리까지 함께 검토해 물류 흐름을 단순화할 수 있습니다.',
 'Product links or names, expected quantity, number of cartons and weight, pickup region, delivery address in Korea and your platform schedule. For repeat items we can also plan storage, fulfilment and returns.',
 '请提供商品链接或品名、预计数量、箱数和重量、出货地区、韩国收货地以及销售平台时间安排。对于长期销售的商品，可一并规划仓储、出库和退货流程。'),
('운송 중 화물이 파손되면 어떻게 되나요?','What happens if cargo is damaged in transit?','运输途中货物损坏怎么办？'),
('선적 전 적하보험 가입을 권장드리며, 화물 특성에 맞는 담보 조건을 함께 설계합니다. 사고 발생 시 현장 사진, 검정 보고서, 클레임 서류 준비를 저희가 대행합니다.',
 'We recommend cargo insurance before shipment and help choose coverage that fits your goods. If damage occurs, we handle photos, survey reports and claim documents for you.',
 '建议出运前投保货运险，并根据货物特性设计承保条件。发生事故时，由我们代为准备现场照片、检验报告和索赔文件。'),
('결제 조건은 어떻게 되나요?','What are the payment terms?','付款条件是什么？'),
('신규 거래는 선적 완료 후 정산이 기본입니다. 세부 결제 조건은 화물 조건과 진행 방식에 따라 견적서에 명시해 드립니다.',
 'For new customers, settlement after shipment is standard. Detailed terms are stated on the quotation according to the cargo and service.',
 '新客户原则上在出运完成后结算，具体付款条件根据货物和操作方式在报价单中注明。'),
('운임 견적 · 물류 상담 문의','Request a Quote · Talk to a Forwarder','运费询价 · 物流咨询'),
('아래 항목을 남겨주시면 담당 포워더가 배정되어 영업일 기준 24시간 이내에 견적과 스케줄을 회신드립니다.',
 'Fill in the form and a dedicated forwarder will reply with a quote and schedule within 24 business hours.',
 '填写以下信息后将为您指派专属货代，在1个工作日（24小时）内回复报价和船期。'),
('견적 요청 · 서류 접수','Quotes · Documents','询价 · 单证接收'),
('네이버 지도에서 보기 ↗','View on map ↗','查看地图 ↗'),
('평일 09:00 – 18:00 (긴급 선적 건 별도 상담)','Mon–Fri 09:00–18:00 KST (urgent shipments by arrangement)','周一至周五 09:00–18:00（韩国时间，紧急货物另行沟通）'),
('주말·공휴일 문의는 다음 영업일 회신','Weekend/holiday inquiries answered next business day','周末及节假日咨询将于下一工作日回复'),
('담당자명','Contact name','联系人'),
('이메일','Email','邮箱'),
('연락처','Phone','电话'),
('운송 유형','Service type','运输方式'),
('FCL (컨테이너 단독)','FCL (full container)','整箱（FCL）'),
('LCL (컨테이너 혼적)','LCL (consolidation)','拼箱（LCL）'),
('항공운송 (Air)','Air freight','空运'),
('통관 대행 / 기타','Customs / Other','清关代理 / 其他'),
('화물 종류','Cargo type','货物种类'),
('출발지','Origin','起运地'),
('도착지','Destination','目的地'),
('문의 내용','Message','咨询内容'),
('품목·중량·부피(CBM)·희망 선적일·인코텀즈를 함께 알려주시면 더 정확한 견적이 가능합니다.',
 'Including product, weight, volume (CBM), target date and Incoterms helps us quote more accurately.',
 '如提供品名、重量、体积（CBM）、预计出运日期和贸易条款，可获得更准确的报价。'),
('내용 보기','Details','查看详情'),
('수집 항목','Data collected','收集项目'),
('회사명, 담당자명, 이메일, 연락처, 문의 내용(화물 정보 포함)','Company, contact name, email, phone, message (including cargo details)','公司名称、联系人、邮箱、电话、咨询内容（含货物信息）'),
('수집 목적','Purpose','收集目的'),
('운임 견적 회신, 물류 상담 및 문의 응대','Replying with quotes and handling logistics inquiries','回复报价、物流咨询及答复'),
('보유 기간','Retention','保存期限'),
('상담 종료 후 1년간 보관 후 파기 (관계 법령에 따라 보관이 필요한 경우 해당 기간)','Deleted 1 year after the inquiry is closed (or as required by law)','咨询结束后保存1年后销毁（法律另有规定的从其规定）'),
('견적 문의 보내기','Send Inquiry','提交询价'),
('2006년 설립 이후 수출입 화주와 함께해 온 국제물류 주선 기업입니다. 해상·항공 운송, 통관, 중국 현지 지사 연계 운송을 하나의 창구에서 관리합니다.',
 'An international freight forwarder serving importers and exporters since 2006, managing ocean and air freight, customs and China branch operations through one point of contact.',
 '自2006年成立以来服务进出口客户的国际货运代理企业，一站式管理海运、空运、清关及中国分公司衔接运输。'),
('사업자등록번호 131-81-99131','Business Reg. No. 131-81-99131','营业执照号 131-81-99131'),
('관세청 정식 등록 국제물류주선업체','Registered international freight forwarder (Korea Customs)','韩国海关正式注册国际货运代理'),
('바로가기','Quick links','快速链接'),
('개인정보처리방침','Privacy Policy (Korean)','隐私政策（韩文）'),
('견적·문의','Contact','询价·联系'),
('담당자 메일','Email us','邮件咨询'),
]

# 문장 안에 같이 쓰이는 고유명사
NAMES = {
 'en': [('거성해운항공(주)','GIANT STAR'),('거성해운항공','GIANT STAR')],
 'zh': [('거성해운항공(주)','GIANT STAR'),('거성해운항공','GIANT STAR')],
}

ADDR = {
 'en': '323 Incheon Tower-daero, Tower A #1111 (Songdo Centroad), Yeonsu-gu, Incheon, Korea',
 'zh': '韩国仁川广域市延寿区仁川塔大路323号 A栋11层1111号（松岛Centroad）',
}

def build(lang):
    s = ko.replace(LANG_CSS,'')
    s = re.sub(r'\s*<!--KO-ONLY-->.*?<!--/KO-ONLY-->', '', s, flags=re.S)
    s = re.sub(r'\s*<div class="lang( m)?">.*?</div>', '', s)
    s = s.replace('  /* 모바일 하단 고정 버튼 */', LANG_CSS + '\n  /* 모바일 하단 고정 버튼 */', 1)
    L = {'en':1,'zh':2}[lang]
    def rep(a, b, count=1, must=True):
        nonlocal s
        if must: assert a in s, (lang, a[:70])
        s = s.replace(a, b, count) if count else s.replace(a, b)

    # ---- head ----
    rep('<html lang="ko">', f'<html lang="{"en" if lang=="en" else "zh-CN"}">')
    if lang=='en':
        title='GIANT STAR SEA & AIR | International Freight Forwarder · Korea–China · Customs'
        desc='GIANT STAR SEA & AIR CO., LTD. is a Korean international freight forwarder founded in 2006. Ocean (FCL/LCL) and air freight, customs clearance, branches in Guangzhou, Yiwu and Weihai, and exports from Korea to Vietnam and worldwide. Korea Customs AEO certified.'
        ogt='GIANT STAR SEA & AIR | International Freight Forwarder'
        ogd='Ocean and air freight, customs clearance, China branches and worldwide exports from Korea. Get a free quote.'
        loc='en_US'
    else:
        title='GIANT STAR SEA & AIR | 韩国国际货运代理 · 中韩物流 · 清关'
        desc='GIANT STAR SEA & AIR CO., LTD. 是成立于2006年的韩国国际货运代理企业，提供海运（整箱/拼箱）、空运、进出口清关，设有广州、义乌、威海分公司，并办理韩国至越南及全球出口。韩国海关AEO认证企业。'
        ogt='GIANT STAR SEA & AIR | 韩国国际货运代理'
        ogd='海运、空运、清关、中国分公司衔接运输及韩国出口，欢迎免费询价。'
        loc='zh_CN'
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s, 1)
    s = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', s, 1)
    s = re.sub(r'<meta name="keywords" content=".*?">\n', '', s, 1)
    s = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{ogt}">', s, 1)
    s = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{ogd}">', s, 1)
    rep('<meta property="og:locale" content="ko_KR">', f'<meta property="og:locale" content="{loc}">')
    rep('<meta property="og:site_name" content="거성해운항공(주)">', '<meta property="og:site_name" content="GIANT STAR SEA &amp; AIR">')
    rep('<link rel="canonical" href="https://www.giantstar.kr/">', f'<link rel="canonical" href="https://www.giantstar.kr/{lang}/">')
    rep('<meta property="og:url" content="https://www.giantstar.kr/">', f'<meta property="og:url" content="https://www.giantstar.kr/{lang}/">')
    s = s.replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
    s = s.replace('assets/og-ko.jpg', f'assets/og-{lang}.jpg')
    s = s.replace('href="privacy.html"', 'href="../privacy.html"')

    # ---- 블로그 배너·블로그 링크·카카오톡 제거 (해외 방문자용) ----
    s = re.sub(r'<!-- =+ 블로그 배너 =+ -->\n<div class="blog">.*?\n</div>\n\n', '', s, 1, re.S)
    s = re.sub(r'\s*<a href="https://blog\.naver\.com/giantstar0"[^>]*>블로그 ↗</a>', '', s, 1)
    s = re.sub(r'\s*<a href="https://blog\.naver\.com/giantstar0"[^>]*>네이버 블로그 ↗</a>', '', s, 1)
    s = re.sub(r'\s*<li><a href="https://blog\.naver\.com/giantstar0"[^>]*>네이버 블로그</a></li>', '', s, 1)
    s = re.sub(r'\s*<a class="btn btn-kakao"[^>]*>.*?카카오톡 문의</a>', '', s, 1, re.S)
    s = re.sub(r'\s*<p style="margin-top:20px"><a class="btn btn-kakao".*?</a></p>', '', s, 1, re.S)
    s = re.sub(r'<!-- 카카오톡 떠 있는 버튼 \(PC\) -->\n<a class="kakao-float".*?</a>\n\n', '', s, 1, re.S)

    # ---- 언어 전환 ----
    sw = {'en':'<a href="../">KO</a><a href="./" class="on" aria-current="page">EN</a><a href="../zh/">中文</a>',
          'zh':'<a href="../">KO</a><a href="../en/">EN</a><a href="./" class="on" aria-current="page">中文</a>'}[lang]
    rep('    <div class="nav-right">\n', f'    <div class="nav-right">\n      <div class="lang">{sw}</div>\n')
    rep('    <a href="#contact">견적 문의</a>\n  </div>', f'    <a href="#contact">견적 문의</a>\n    <div class="lang m">{sw}</div>\n  </div>')

    # ---- 전화번호 (해외: 대표번호 국제 형식) ----
    intl = '+82-32-883-3591'
    rep('<a class="tel" href="tel:15445421">', '<a class="tel" href="tel:+82328833591">')
    rep('        견적·상담 1544-5421\n      </a>', f'        {intl}\n      </a>')
    rep('1.7 2z"/></svg>견적·상담 1544-5421</span>', f'1.7 2z"/></svg>{intl}</span>')
    fax = {'en':'Main line · Fax +82-32-883-3589/90','zh':'总机 · 传真 +82-32-883-3589/90'}[lang]
    rep('<div><b><a href="tel:15445421">견적·상담 1544-5421</a></b><small>대표번호 <a href="tel:0328833591">032-883-3591</a> · 팩스 032-883-3589/90</small></div>',
        f'<div><b><a href="tel:+82328833591">{intl}</a></b><small>{fax}</small></div>')
    rep('        <li>견적·상담 <a href="tel:15445421">1544-5421</a></li>\n        <li>대표 <a href="tel:0328833591">032-883-3591</a></li>',
        f'        <li><a href="tel:+82328833591">{intl}</a></li>')
    mob = {'en':('Call','Email','Get a Quote'),'zh':('电话','邮件','询价')}[lang]
    rep('<a href="tel:15445421">전화 상담</a>', f'<a href="tel:+82328833591">{mob[0]}</a>')
    s = re.sub(r'<a class="k" href="https://pf\.kakao\.com/_MVJxfn/chat"[^>]*>.*?카카오톡</a>',
               f'<a class="k" href="mailto:mail@giantstar.kr">{mob[1]}</a>', s, 1, re.S)
    rep('<a class="q" href="#contact">견적 문의</a>', f'<a class="q" href="#contact">{mob[2]}</a>')

    # ---- 주소 ----
    s = s.replace('인천광역시 연수구 인천타워대로 323, A동 11층 1111호 (송도동, 송도센트로드)', ADDR[lang])

    # ---- 제목 줄바꿈이 있는 문구 ----
    h1 = {'en':'Import &amp; export logistics,<br>handled end to end<br>by <em>GIANT STAR</em>',
          'zh':'进出口物流的复杂流程，<br>由<em>GIANT STAR</em><br>提供全程托管服务'}[lang]
    rep('<h1>수출입 물류의 복잡한 과정을<br><em>거성해운항공</em>이 끝까지<br>책임집니다</h1>', f'<h1>{h1}</h1>')
    sub = {'en':'From imports out of China to exports to Vietnam and worldwide. We manage ocean and air freight, import/export customs, China branch operations and inland delivery through one point of contact, making international shipping simple for shippers and logistics managers.',
           'zh':'从中国进口到越南及全球出口。海运·空运国际运输、进出口清关、中国分公司衔接运输及内陆配送，一个窗口统一管理，让货主和物流负责人的国际运输更简单。'}[lang]
    rep('<p class="sub">중국 수입부터 베트남·전세계 수출까지. 해상·항공 국제운송, 수출입 통관, 중국 현지 지사 연계 운송, 내륙 배송을 한 창구에서 관리합니다. 거성해운항공(주)는 화주와 물류담당자의 국제운송 업무를 간소화하는 종합물류회사입니다.</p>', f'<p class="sub">{sub}</p>')
    why = {'en':'Why shippers come back:<br>predictability','zh':'客户复选的理由：<br>全程可预期'}[lang]
    rep('<h2 class="title">화주가 다시 찾는 이유는<br>결국 ‘예측 가능함’입니다</h2>', f'<h2 class="title">{why}</h2>')
    ab = {'en':'International freight forwarding<br>since 2006','zh':'自2006年起<br>专注国际货运代理'}[lang]
    rep('<h2 class="title">2006년부터 이어온<br>국제물류 주선 전문기업</h2>', f'<h2 class="title">{ab}</h2>')
    rep('<dd>2006년 10월</dd>', '<dd>' + {'en':'October 2006','zh':'2006年10月'}[lang] + '</dd>')
    rep('<dd>거성해운항공(주) · GIANT STAR SEA &amp; AIR CO., LTD.</dd>', '<dd>GIANT STAR SEA &amp; AIR CO., LTD.</dd>')
    rep('<h4>거성해운항공(주) · GIANT STAR SEA &amp; AIR CO., LTD.</h4>', '<h4>GIANT STAR SEA &amp; AIR CO., LTD.</h4>')

    # ---- 개인정보 동의 ----
    agree = {'en':'[Required] I agree to the collection and use of my personal information.','zh':'[必选] 同意收集和使用个人信息。'}[lang]
    rep('<span>[필수] 개인정보 수집·이용에 동의합니다.</span>', f'<span>{agree}</span>')
    refuse = {'en':'You may refuse consent, but then we cannot accept inquiries through this form. In that case please contact us by email (mail@giantstar.kr) or phone (+82-32-883-3591).',
              'zh':'您可以拒绝同意，但将无法通过本表单提交询价。届时请通过邮件（mail@giantstar.kr）或电话（+82-32-883-3591）联系我们。'}[lang]
    s = re.sub(r'<p>개인정보 수집·이용에 동의하지 않으실 수 있으며.*?</p>', f'<p>{refuse}</p>', s, 1, re.S)

    # ---- 폼 placeholder / aria ----
    ph = {'en':('e.g. Guangzhou, China','e.g. Incheon, Korea'),'zh':('例：中国广州','例：韩国仁川')}[lang]
    rep('placeholder="예: 중국 광저우"', f'placeholder="{ph[0]}"'); rep('placeholder="예: 인천"', f'placeholder="{ph[1]}"')
    aria = {'en':{'거성해운항공 홈':'GIANT STAR home','거성해운항공(주)':'GIANT STAR SEA & AIR','주요 메뉴':'Main menu','메뉴 열기':'Open menu','주요 상담 구간':'Main trade lanes','빠른 문의':'Quick contact'},
            'zh':{'거성해운항공 홈':'GIANT STAR 首页','거성해운항공(주)':'GIANT STAR SEA & AIR','주요 메뉴':'主菜单','메뉴 열기':'打开菜单','주요 상담 구간':'主要服务航线','빠른 문의':'快速联系'}}[lang]
    for k,v in aria.items():
        s = s.replace(f'aria-label="{k}"', f'aria-label="{v}"').replace(f'alt="{k}"', f'alt="{v}"')
    s = s.replace("textContent:'거성해운항공(주)'", "textContent:'GIANT STAR'")

    # ---- 스크립트 문구 ----
    js = {
     'en': [("labels = {company:'회사명',name:'담당자명',email:'이메일',phone:'연락처',mode:'운송 유형',cargo:'화물 종류',origin:'출발지',destination:'도착지',message:'문의 내용',agree:'개인정보 수집·이용 동의'}",
             "labels = {company:'Company',name:'Contact name',email:'Email',phone:'Phone',mode:'Service type',cargo:'Cargo type',origin:'Origin',destination:'Destination',message:'Message',agree:'Privacy consent'}"),
            ("'필수 항목을 입력해 주세요: '","'Please fill in the required fields: '"),
            ("data.agree = '동의함';","data.agree = 'Agreed';"),
            ("`[홈페이지 견적문의] ${data.company}","`[Website Inquiry EN] ${data.company}"),
            ("'메일 프로그램이 열리면 그대로 보내기를 눌러 주세요. 열리지 않으면 ' + TO_EMAIL + ' 로 보내주시거나 견적·상담 1544-5421로 연락 주세요.'",
             "'Your email app will open — just press send. If it does not, email ' + TO_EMAIL + ' or call +82-32-883-3591.'"),
            ("'전송 중...'","'Sending...'"),
            ("from_name: '거성해운항공 홈페이지'","from_name: 'GIANT STAR website (EN)'"),
            ("'문의가 정상 접수되었습니다. 영업일 기준 24시간 이내에 회신드리겠습니다.'","'Thank you! Your inquiry has been received. We will reply within 24 business hours.'"),
            ("'전송에 실패했습니다. 견적·상담 1544-5421 또는 ' + TO_EMAIL + ' 로 연락 주세요.'","'Sending failed. Please email ' + TO_EMAIL + ' or call +82-32-883-3591.'"),
            ("btn.textContent = '견적 문의 보내기';","btn.textContent = 'Send Inquiry';")],
     'zh': [("labels = {company:'회사명',name:'담당자명',email:'이메일',phone:'연락처',mode:'운송 유형',cargo:'화물 종류',origin:'출발지',destination:'도착지',message:'문의 내용',agree:'개인정보 수집·이용 동의'}",
             "labels = {company:'公司名称',name:'联系人',email:'邮箱',phone:'电话',mode:'运输方式',cargo:'货物种类',origin:'起运地',destination:'目的地',message:'咨询内容',agree:'个人信息同意'}"),
            ("'필수 항목을 입력해 주세요: '","'请填写必填项：'"),
            ("data.agree = '동의함';","data.agree = '同意';"),
            ("`[홈페이지 견적문의] ${data.company}","`[Website Inquiry ZH] ${data.company}"),
            ("'메일 프로그램이 열리면 그대로 보내기를 눌러 주세요. 열리지 않으면 ' + TO_EMAIL + ' 로 보내주시거나 견적·상담 1544-5421로 연락 주세요.'",
             "'邮件程序打开后请直接发送。如未打开，请发送邮件至 ' + TO_EMAIL + ' 或致电 +82-32-883-3591。'"),
            ("'전송 중...'","'发送中...'"),
            ("from_name: '거성해운항공 홈페이지'","from_name: 'GIANT STAR website (ZH)'"),
            ("'문의가 정상 접수되었습니다. 영업일 기준 24시간 이내에 회신드리겠습니다.'","'提交成功！我们将在1个工作日内回复。'"),
            ("'전송에 실패했습니다. 견적·상담 1544-5421 또는 ' + TO_EMAIL + ' 로 연락 주세요.'","'发送失败，请发送邮件至 ' + TO_EMAIL + ' 或致电 +82-32-883-3591。'"),
            ("btn.textContent = '견적 문의 보내기';","btn.textContent = '提交询价';")],
    }[lang]
    for a,b in js: rep(a,b)

    # ---- 본문 문구 번역 (긴 문구부터, 태그 사이 텍스트만) ----
    table = {k: (e if L==1 else z) for k,e,z in T}
    def tx(m):
        raw = m.group(1); t = raw.strip()
        if t in table:
            return '>' + raw.replace(t, table[t]) + '<'
        return m.group(0)
    head, body = s.split('<body>',1)
    body_html, script = body.split('<script>',1)
    body_html = re.sub(r'>([^<>]*[가-힣][^<>]*)<', tx, body_html)
    for a,b in NAMES[lang]:
        body_html = body_html.replace(a,b)
    s = head + '<body>' + body_html + '<script>' + script

    # 남은 한글 확인 (주석 제외)
    vis = re.sub(r'<!--.*?-->','', body_html, flags=re.S)
    left = sorted(set(re.findall(r'[^<>"\n]*[가-힣][^<>"\n]*', vis)))
    js_left = [l for l in re.findall(r"'[^'\n]*[가-힣][^'\n]*'", re.sub(r'/\*.*?\*/','',script,flags=re.S)) ]
    return s, left, js_left

LANG_CSS = '''
  /* 언어 전환 */
  .lang{display:flex;border:1px solid var(--line);border-radius:7px;overflow:hidden;font-size:12.5px;font-weight:600}
  .lang a{padding:6px 9px;color:var(--muted)}
  .lang a+a{border-left:1px solid var(--line)}
  .lang a.on{background:var(--navy);color:#fff}
  .lang a:hover:not(.on){color:var(--signal)}
  .mobile-menu .lang.m{margin:12px 20px;display:inline-flex}
  .mobile-menu .lang.m a{display:inline-block;padding:8px 14px;border-bottom:0}
  .lang.m{display:none}
  .mobile-menu .lang.m{display:inline-flex}
'''

if __name__ == '__main__':
    os.makedirs(os.path.join(SRC,'en'), exist_ok=True); os.makedirs(os.path.join(SRC,'zh'), exist_ok=True)
    for lang in ('en','zh'):
        out, left, jsl = build(lang)
        out = out.replace('    .mobile-cta a.k{background:var(--kakao)}','    .mobile-cta a.k{background:var(--tint)}')
        if lang=='zh':
            out = out.replace('  /* 언어 전환 */','  body{font-family:"Pretendard Variable",Pretendard,"PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif;word-break:normal;line-break:strict}\n  /* 언어 전환 */',1)
        if lang=='en':
            # 영어 페이지: 회사명은 풀네임 GIANT STAR SEA & AIR 로 통일
            h, b = out.split('<body>',1)
            bh, sc = b.split('<script>',1)
            bh = re.sub(r'GIANT STAR(?! SEA)', 'GIANT STAR SEA &amp; AIR', bh)
            out = h + '<body>' + bh + '<script>' + sc
        if lang=='zh':
            # 중국어 페이지: 회사 중문명 巨星海运航空
            h, b = out.split('<body>',1)
            bh, sc = b.split('<script>',1)
            bh = bh.replace('<dd>GIANT STAR SEA &amp; AIR CO., LTD.</dd>','<dd>巨星海运航空 · GIANT STAR SEA &amp; AIR CO., LTD.</dd>')
            bh = bh.replace('<h4>GIANT STAR SEA &amp; AIR CO., LTD.</h4>','<h4>巨星海运航空 · GIANT STAR SEA &amp; AIR CO., LTD.</h4>')
            bh = re.sub(r'GIANT STAR(?! SEA)', '巨星海运航空', bh)
            bh = re.sub(r'巨星海运航空 (?=[\u4e00-\u9fff])', '巨星海运航空', bh)
            h = h.replace('<title>GIANT STAR SEA & AIR | ','<title>巨星海运航空 GIANT STAR SEA & AIR | ')
            h = h.replace('content="GIANT STAR SEA & AIR CO., LTD. 是','content="巨星海运航空（GIANT STAR SEA & AIR CO., LTD.）是')
            h = h.replace('<meta property="og:title" content="GIANT STAR SEA & AIR | ','<meta property="og:title" content="巨星海运航空 | ')
            h = h.replace('<meta property="og:site_name" content="GIANT STAR SEA &amp; AIR">','<meta property="og:site_name" content="巨星海运航空">')
            out = h + '<body>' + bh + '<script>' + sc
        open(os.path.join(SRC, lang, 'index.html'),'w',encoding='utf-8').write(out)
        print(lang, 'LEFT:', left, 'JS:', jsl)
