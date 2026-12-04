# Terra Brain 자료 확장 계획 — IT 분야 담당 10명 (주제 목록)

작성: 2026-12-02 (같은 날 갱신: 개발자가 5개 담당 추가 결정, 앞의 5개 목록은 X 없이 전체 진행으로 확정). 이 파일은 **제목만 있는 후보 목록**이야. 문서 내용은 아직 없다.

- 파일 이름 규칙: `docs/담당_주제.txt` (예: `network_arp.txt`)
- ✔ 는 이미 만들어진 문서야 (AI 초안은 개발자가 검수함, 2026-12-04)
- 담당 경계: `system`은 OS·서버 운영, `devops`는 Git·컨테이너·배포 자동화, `programming`은 언어와 개발 습관, `algorithm`은 자료구조·알고리즘·복잡도, `database`는 SQL·DB 설계·운영, `cloud`는 AWS 중심 클라우드
- 뺄 것은 줄 맨 앞에 `X`를 붙이면 된다.


## 네트워크 (network)

이미 있음 9개 + 새 후보 92개 = **101개**

**✔ 이미 있음:** `network_dhcp` DHCP, `network_dns` DNS, `network_firewall` 방화벽, `network_nat` NAT, `network_subnet` 서브넷, `network_tcp` TCP와 UDP, `network_http` HTTP, `network_osi` OSI 7계층, `network_routing` 라우팅


### A. 기본 개념

- [ ]  10. `network_ip_address` — IP 주소
- [ ]  11. `network_ipv4_ipv6` — IPv4와 IPv6
- [ ]  12. `network_mac_address` — MAC 주소
- [ ]  13. `network_arp` — ARP
- [ ]  14. `network_icmp_ping` — ICMP와 ping
- [ ]  15. `network_traceroute` — traceroute
- [ ]  16. `network_packet_frame` — 패킷과 프레임
- [ ]  17. `network_mtu` — MTU와 단편화
- [ ]  18. `network_bandwidth_latency` — 대역폭과 지연
- [ ]  19. `network_throughput` — 처리량과 병목
- [ ]  20. `network_jitter_loss` — 지터와 패킷 손실
- [ ]  21. `network_port_number` — 포트 번호
- [ ]  22. `network_socket` — 소켓
- [ ]  23. `network_client_server` — 클라이언트-서버 모델
- [ ]  24. `network_cast_types` — 유니캐스트·멀티캐스트·브로드캐스트

### B. 장비와 구성

- [ ]  25. `network_hub_switch` — 허브와 스위치
- [ ]  26. `network_l3_switch` — 라우터와 L3 스위치
- [ ]  27. `network_modem_ont` — 모뎀과 ONT
- [ ]  28. `network_wireless_ap` — 무선 공유기와 AP
- [ ]  29. `network_nic` — 네트워크 카드
- [ ]  30. `network_vlan` — VLAN
- [ ]  31. `network_trunk_tagging` — 트렁크와 태깅
- [ ]  32. `network_stp` — 스패닝 트리(STP)
- [ ]  33. `network_link_aggregation` — 링크 어그리게이션
- [ ]  34. `network_lan_wan` — LAN·MAN·WAN
- [ ]  35. `network_topology` — 네트워크 토폴로지
- [ ]  36. `network_ethernet` — 이더넷

### C. 라우팅과 주소

- [ ]  37. `network_static_routing` — 정적 라우팅
- [ ]  38. `network_ospf` — OSPF
- [ ]  39. `network_rip` — RIP
- [ ]  40. `network_bgp` — BGP
- [ ]  41. `network_default_gateway` — 기본 게이트웨이
- [ ]  42. `network_cidr` — CIDR
- [ ]  43. `network_vlsm` — VLSM
- [ ]  44. `network_private_ip` — 사설 IP 대역
- [ ]  45. `network_public_ip` — 공인 IP와 유동·고정 IP
- [ ]  46. `network_nat_types` — NAT 종류
- [ ]  47. `network_port_forwarding` — 포트 포워딩
- [ ]  48. `network_cgnat` — CGNAT
- [ ]  49. `network_ipv6_address` — IPv6 주소 체계
- [ ]  50. `network_dual_stack` — 듀얼 스택과 전환 기술

### D. 전송·응용 프로토콜

- [ ]  51. `network_tcp_handshake` — TCP 3-way 핸드셰이크
- [ ]  52. `network_tcp_teardown` — TCP 연결 종료
- [ ]  53. `network_tcp_flow_control` — TCP 흐름 제어
- [ ]  54. `network_tcp_congestion` — TCP 혼잡 제어
- [ ]  55. `network_tcp_retransmission` — TCP 재전송
- [ ]  56. `network_udp` — UDP
- [ ]  57. `network_quic` — QUIC
- [ ]  58. `network_http2_http3` — HTTP/2와 HTTP/3
- [ ]  59. `network_http_methods` — HTTP 메서드
- [ ]  60. `network_http_status` — HTTP 상태 코드
- [ ]  61. `network_http_headers` — HTTP 헤더
- [ ]  62. `network_http_cache` — HTTP 캐시
- [ ]  63. `network_websocket` — WebSocket
- [ ]  64. `network_rest_api` — REST API
- [ ]  65. `network_grpc` — gRPC
- [ ]  66. `network_mqtt` — MQTT
- [ ]  67. `network_smtp` — SMTP
- [ ]  68. `network_ntp` — NTP
- [ ]  69. `network_dns_records` — DNS 레코드
- [ ]  70. `network_dns_resolution` — DNS 재귀·반복 질의
- [ ]  71. `network_dns_cache_ttl` — DNS 캐시와 TTL

### E. 인프라 서비스

- [ ]  72. `network_load_balancer` — 로드 밸런서
- [ ]  73. `network_reverse_proxy` — 리버스 프록시
- [ ]  74. `network_forward_proxy` — 포워드 프록시
- [ ]  75. `network_cdn` — CDN
- [ ]  76. `network_vpn` — VPN
- [ ]  77. `network_vpn_protocols` — IPsec·OpenVPN·WireGuard
- [ ]  78. `network_dmz` — DMZ
- [ ]  79. `network_qos` — QoS
- [ ]  80. `network_wifi_standards` — 와이파이 규격
- [ ]  81. `network_wifi_security` — 와이파이 보안(WPA2·WPA3)
- [ ]  82. `network_wifi_channels` — 와이파이 채널과 간섭
- [ ]  83. `network_mobile_network` — 4G·5G 이동통신
- [ ]  84. `network_sdn` — SDN
- [ ]  85. `network_cloud_vpc` — 클라우드 VPC
- [ ]  86. `network_container_network` — 컨테이너 네트워크
- [ ]  87. `network_dhcp_relay` — DHCP 릴레이

### F. 점검과 운영

- [ ]  88. `network_troubleshooting_order` — 장애 점검 순서
- [ ]  89. `network_ping_loss_analysis` — ping 손실 해석
- [ ]  90. `network_nslookup_dig` — nslookup과 dig
- [ ]  91. `network_netstat_ss` — netstat과 ss
- [ ]  92. `network_curl_wget` — curl과 wget
- [ ]  93. `network_wireshark` — Wireshark 패킷 캡처
- [ ]  94. `network_tcpdump` — tcpdump
- [ ]  95. `network_monitoring` — 네트워크 모니터링
- [ ]  96. `network_ip_conflict` — IP 충돌
- [ ]  97. `network_dns_failure` — DNS 장애 증상
- [ ]  98. `network_slow_internet` — 인터넷이 느린 원인
- [ ]  99. `network_wifi_weak` — 와이파이가 약할 때
- [ ] 100. `network_firewall_types` — 방화벽 종류와 상태 기반 검사
- [ ] 101. `network_acl` — 접근 제어 목록(ACL)

## 보안 (security)

이미 있음 8개 + 새 후보 114개 = **122개**

**✔ 이미 있음:** `security_encryption` 암호화, `security_https` HTTPS, `security_password` 비밀번호, `security_sql_injection` SQL 인젝션, `security_xss` XSS, `security_csrf` CSRF, `security_authentication` 인증과 인가, `security_phishing` 피싱


### A. 보안 기본

- [ ]   9. `security_cia_triad` — 기밀성·무결성·가용성
- [ ]  10. `security_threat_vuln_risk` — 위협·취약점·위험
- [ ]  11. `security_attack_surface` — 공격 표면
- [ ]  12. `security_defense_in_depth` — 심층 방어
- [ ]  13. `security_least_privilege` — 최소 권한 원칙
- [ ]  14. `security_zero_trust` — 제로 트러스트
- [ ]  15. `security_risk_assessment` — 위험 평가
- [ ]  16. `security_cve_cvss` — CVE와 CVSS
- [ ]  17. `security_patch_management` — 패치 관리
- [ ]  18. `security_vuln_scanning` — 취약점 점검
- [ ]  19. `security_pentest` — 모의 해킹
- [ ]  20. `security_bug_bounty` — 버그 바운티
- [ ]  21. `security_threat_modeling` — 위협 모델링(STRIDE)
- [ ]  22. `security_mitre_attack` — MITRE ATT&CK
- [ ]  23. `security_kill_chain` — 사이버 킬체인
- [ ]  24. `security_security_by_design` — 보안 설계 원칙

### B. 암호

- [ ]  25. `security_symmetric_key` — 대칭키 암호
- [ ]  26. `security_asymmetric_key` — 공개키 암호
- [ ]  27. `security_hash_function` — 해시 함수
- [ ]  28. `security_digital_signature` — 전자서명
- [ ]  29. `security_certificate_pki` — 인증서와 PKI
- [ ]  30. `security_tls_handshake` — TLS 핸드셰이크
- [ ]  31. `security_key_exchange` — 키 교환(Diffie-Hellman)
- [ ]  32. `security_aes` — AES
- [ ]  33. `security_rsa` — RSA
- [ ]  34. `security_ecc` — 타원곡선 암호
- [ ]  35. `security_hmac` — HMAC
- [ ]  36. `security_salt_pepper` — 솔트와 페퍼
- [ ]  37. `security_password_hashing` — 비밀번호 해시(bcrypt·argon2)
- [ ]  38. `security_csprng` — 난수와 CSPRNG
- [ ]  39. `security_key_management` — 키 관리
- [ ]  40. `security_e2ee` — 종단간 암호화
- [ ]  41. `security_disk_encryption` — 디스크 암호화
- [ ]  42. `security_pqc` — 양자내성암호(PQC)

### C. 웹 취약점

- [ ]  43. `security_owasp_top10` — OWASP Top 10
- [ ]  44. `security_command_injection` — 명령어 주입
- [ ]  45. `security_path_traversal` — 경로 탐색
- [ ]  46. `security_file_upload` — 파일 업로드 취약점
- [ ]  47. `security_ssrf` — SSRF
- [ ]  48. `security_xxe` — XXE
- [ ]  49. `security_idor` — IDOR
- [ ]  50. `security_broken_access_control` — 접근 제어 취약점
- [ ]  51. `security_session_hijacking` — 세션 하이재킹
- [ ]  52. `security_session_fixation` — 세션 고정
- [ ]  53. `security_clickjacking` — 클릭재킹
- [ ]  54. `security_open_redirect` — 오픈 리다이렉트
- [ ]  55. `security_cors` — CORS
- [ ]  56. `security_csp` — 콘텐츠 보안 정책(CSP)
- [ ]  57. `security_cookie_flags` — 쿠키 보안 속성
- [ ]  58. `security_deserialization` — 역직렬화 취약점
- [ ]  59. `security_ssti` — 템플릿 주입
- [ ]  60. `security_nosql_injection` — NoSQL 주입
- [ ]  61. `security_rate_limiting` — 요청 속도 제한
- [ ]  62. `security_input_validation` — 입력 검증
- [ ]  63. `security_output_encoding` — 출력 인코딩
- [ ]  64. `security_prepared_statement` — 준비된 구문

### D. 네트워크·시스템 공격

- [ ]  65. `security_mitm` — 중간자 공격
- [ ]  66. `security_arp_spoofing` — ARP 스푸핑
- [ ]  67. `security_dns_spoofing` — DNS 스푸핑
- [ ]  68. `security_ddos` — DDoS
- [ ]  69. `security_port_scan` — 포트 스캔
- [ ]  70. `security_sniffing` — 스니핑
- [ ]  71. `security_brute_force` — 무차별 대입
- [ ]  72. `security_credential_stuffing` — 크리덴셜 스터핑
- [ ]  73. `security_password_spraying` — 패스워드 스프레잉
- [ ]  74. `security_rainbow_table` — 레인보우 테이블
- [ ]  75. `security_replay_attack` — 재전송 공격
- [ ]  76. `security_privilege_escalation` — 권한 상승
- [ ]  77. `security_buffer_overflow` — 버퍼 오버플로
- [ ]  78. `security_rootkit` — 루트킷
- [ ]  79. `security_backdoor` — 백도어
- [ ]  80. `security_botnet` — 봇넷

### E. 악성코드·사회공학

- [ ]  81. `security_malware_types` — 악성코드 종류
- [ ]  82. `security_ransomware` — 랜섬웨어
- [ ]  83. `security_trojan` — 트로이 목마
- [ ]  84. `security_virus_worm` — 바이러스와 웜
- [ ]  85. `security_spyware_keylogger` — 스파이웨어와 키로거
- [ ]  86. `security_cryptojacking` — 크립토재킹
- [ ]  87. `security_social_engineering` — 사회공학
- [ ]  88. `security_bec` — BEC(이메일 사칭)
- [ ]  89. `security_supply_chain` — 공급망 공격
- [ ]  90. `security_zero_day` — 제로데이
- [ ]  91. `security_apt` — APT
- [ ]  92. `security_insider_threat` — 내부자 위협

### F. 방어와 운영

- [ ]  93. `security_waf` — WAF
- [ ]  94. `security_ids_ips` — IDS와 IPS
- [ ]  95. `security_siem` — SIEM
- [ ]  96. `security_edr` — EDR
- [ ]  97. `security_antivirus` — 백신
- [ ]  98. `security_sandbox` — 샌드박스
- [ ]  99. `security_honeypot` — 허니팟
- [ ] 100. `security_mfa` — 다중 인증(MFA)
- [ ] 101. `security_sso` — SSO
- [ ] 102. `security_passkey` — 패스키
- [ ] 103. `security_password_manager` — 비밀번호 관리자
- [ ] 104. `security_backup_321` — 백업과 3-2-1 규칙
- [ ] 105. `security_incident_response` — 침해사고 대응
- [ ] 106. `security_forensics` — 디지털 포렌식
- [ ] 107. `security_security_logging` — 보안 로그 분석
- [ ] 108. `security_hardening` — 시스템 하드닝
- [ ] 109. `security_secrets_management` — 비밀 값 관리(.env)
- [ ] 110. `security_container_security` — 컨테이너 보안
- [ ] 111. `security_cloud_iam` — 클라우드 IAM
- [ ] 112. `security_devsecops` — DevSecOps
- [ ] 113. `security_sast_dast` — SAST와 DAST
- [ ] 114. `security_dependency_scanning` — 의존성 취약점 점검

### G. 표준·법규·AI 보안

- [ ] 115. `security_iso27001` — ISO 27001
- [ ] 116. `security_isms_p` — ISMS-P
- [ ] 117. `security_nist_csf` — NIST CSF
- [ ] 118. `security_privacy_law` — 개인정보 보호
- [ ] 119. `security_data_classification` — 데이터 분류
- [ ] 120. `security_dlp` — 정보 유출 방지(DLP)
- [ ] 121. `security_llm_threats` — LLM 보안 위협
- [ ] 122. `security_rag_poisoning` — RAG 오염 공격

## AI (ai)

이미 있음 7개 + 새 후보 108개 = **115개**

**✔ 이미 있음:** `ai_embedding` 임베딩, `ai_hallucination` 환각, `ai_quantization` 양자화, `ai_rag` RAG, `ai_transformer` 트랜스포머, `ai_overfitting` 과적합, `ai_prompt` 프롬프트


### A. 머신러닝 기초

- [x]   8. `ai_machine_learning` — 머신러닝이란 (2026-12-04, AI 초안 → 개발자 검수)
- [x]   9. `ai_deep_learning` — 딥러닝 (2026-12-04, AI 초안 → 개발자 검수)
- [ ]  10. `ai_supervised` — 지도학습
- [ ]  11. `ai_unsupervised` — 비지도학습
- [ ]  12. `ai_reinforcement` — 강화학습
- [ ]  13. `ai_self_supervised` — 자기지도학습
- [ ]  14. `ai_features` — 특징(피처)
- [ ]  15. `ai_dataset` — 데이터셋 구성
- [ ]  16. `ai_data_cleaning` — 데이터 정제
- [ ]  17. `ai_labeling` — 라벨링
- [ ]  18. `ai_data_augmentation` — 데이터 증강
- [ ]  19. `ai_bias_variance` — 편향-분산
- [ ]  20. `ai_regularization` — 규제
- [ ]  21. `ai_cross_validation` — 교차 검증
- [ ]  22. `ai_hyperparameter` — 하이퍼파라미터
- [ ]  23. `ai_loss_function` — 손실 함수
- [ ]  24. `ai_gradient_descent` — 경사 하강법
- [ ]  25. `ai_backpropagation` — 역전파
- [ ]  26. `ai_activation` — 활성화 함수
- [ ]  27. `ai_optimizers` — 옵티마이저(Adam)
- [ ]  28. `ai_learning_rate` — 학습률
- [ ]  29. `ai_batch_epoch` — 배치와 에폭
- [ ]  30. `ai_normalization` — 정규화
- [ ]  31. `ai_dropout` — 드롭아웃

### B. 고전 모델·평가

- [ ]  32. `ai_linear_regression` — 선형 회귀
- [ ]  33. `ai_logistic_regression` — 로지스틱 회귀
- [ ]  34. `ai_decision_tree` — 결정 트리
- [ ]  35. `ai_random_forest` — 랜덤 포레스트
- [ ]  36. `ai_gradient_boosting` — 그래디언트 부스팅
- [ ]  37. `ai_svm` — SVM
- [ ]  38. `ai_knn` — k-최근접 이웃
- [ ]  39. `ai_naive_bayes` — 나이브 베이즈
- [ ]  40. `ai_kmeans` — k-평균 군집
- [ ]  41. `ai_pca` — 차원 축소(PCA)
- [ ]  42. `ai_isolation_forest` — 이상 탐지(Isolation Forest)
- [ ]  43. `ai_dbscan` — DBSCAN
- [ ]  44. `ai_metrics_classification` — 분류 평가 지표
- [ ]  45. `ai_metrics_regression` — 회귀 평가 지표
- [ ]  46. `ai_confusion_matrix` — 혼동 행렬
- [ ]  47. `ai_roc_auc` — ROC와 AUC

### C. 딥러닝 모델

- [ ]  48. `ai_neural_network` — 신경망
- [ ]  49. `ai_cnn` — CNN
- [ ]  50. `ai_rnn` — RNN
- [ ]  51. `ai_lstm` — LSTM
- [ ]  52. `ai_encoder_decoder` — 인코더-디코더
- [ ]  53. `ai_bert` — BERT
- [ ]  54. `ai_gpt` — GPT 계열
- [ ]  55. `ai_tokenization` — 토큰화
- [ ]  56. `ai_subword_bpe` — 서브워드와 BPE
- [ ]  57. `ai_context_window` — 컨텍스트 윈도우
- [ ]  58. `ai_kv_cache` — KV 캐시
- [ ]  59. `ai_positional_encoding` — 위치 인코딩
- [ ]  60. `ai_moe` — 전문가 혼합(MoE)
- [ ]  61. `ai_diffusion` — 확산 모델
- [ ]  62. `ai_gan` — GAN
- [ ]  63. `ai_autoencoder` — 오토인코더
- [ ]  64. `ai_vit` — 비전 트랜스포머
- [ ]  65. `ai_multimodal` — 멀티모달
- [ ]  66. `ai_speech_recognition` — 음성 인식
- [ ]  67. `ai_tts` — 음성 합성
- [ ]  68. `ai_ocr` — OCR

### D. LLM 학습과 활용

- [ ]  69. `ai_pretraining` — 사전 학습
- [ ]  70. `ai_finetuning` — 파인튜닝
- [ ]  71. `ai_lora` — LoRA
- [ ]  72. `ai_qlora` — QLoRA
- [ ]  73. `ai_instruction_tuning` — 지시 튜닝
- [ ]  74. `ai_rlhf` — RLHF
- [ ]  75. `ai_dpo` — DPO
- [ ]  76. `ai_distillation` — 지식 증류
- [ ]  77. `ai_scaling_laws` — 스케일링 법칙
- [ ]  78. `ai_sampling` — 샘플링(top-k·top-p)
- [ ]  79. `ai_chain_of_thought` — 사고 연쇄
- [ ]  80. `ai_function_calling` — 함수 호출
- [ ]  81. `ai_agents` — AI 에이전트
- [ ]  82. `ai_mcp` — MCP
- [ ]  83. `ai_structured_output` — 구조화 출력
- [ ]  84. `ai_llm_evaluation` — LLM 평가와 벤치마크
- [ ]  85. `ai_llm_as_judge` — LLM 심사관

### E. 검색과 RAG

- [ ]  86. `ai_chunking` — 청킹 전략
- [ ]  87. `ai_vector_db` — 벡터 데이터베이스
- [ ]  88. `ai_ann_hnsw` — 근사 최근접 탐색(HNSW)
- [ ]  89. `ai_cosine_similarity` — 코사인 유사도
- [ ]  90. `ai_bm25` — BM25
- [ ]  91. `ai_hybrid_search` — 하이브리드 검색
- [ ]  92. `ai_reranking` — 리랭킹
- [ ]  93. `ai_query_rewriting` — 질의 재작성
- [ ]  94. `ai_rag_evaluation` — RAG 평가
- [ ]  95. `ai_rag_citation` — 출처 표기
- [ ]  96. `ai_rag_failure_types` — RAG 실패 유형
- [ ]  97. `ai_embedding_models` — 임베딩 모델 비교
- [ ]  98. `ai_multilingual_embedding` — 다국어 임베딩
- [ ]  99. `ai_knowledge_graph` — 지식 그래프
- [ ] 100. `ai_graphrag` — GraphRAG

### F. 운영·윤리

- [ ] 101. `ai_gpu` — GPU와 AI
- [ ] 102. `ai_vram_estimate` — VRAM 계산
- [ ] 103. `ai_inference_latency` — 추론과 지연
- [ ] 104. `ai_serving_batching` — 서빙과 배치
- [ ] 105. `ai_quant_formats` — GGUF·AWQ·GPTQ
- [ ] 106. `ai_mlops` — MLOps
- [ ] 107. `ai_model_monitoring` — 모델 모니터링
- [ ] 108. `ai_data_drift` — 데이터 드리프트
- [ ] 109. `ai_ai_safety` — AI 안전
- [ ] 110. `ai_bias_fairness` — 편향과 공정성
- [ ] 111. `ai_explainability` — 설명 가능성
- [ ] 112. `ai_ai_privacy` — 개인정보와 AI
- [ ] 113. `ai_ai_copyright` — AI와 저작권
- [ ] 114. `ai_ai_regulation` — AI 규제
- [ ] 115. `ai_token_cost` — 토큰 비용

## 시스템 (system)

이미 있음 7개 + 새 후보 93개 = **100개**

**✔ 이미 있음:** `system_cron` cron, `system_linux_permission` 파일 권한, `system_linux_process` 프로세스, `system_log` 로그, `system_filesystem` 디렉터리 구조, `system_ssh` SSH, `system_package` 패키지 관리


### A. 셸과 기본 명령

- [ ]   8. `system_shell` — 셸
- [ ]   9. `system_bash_basics` — bash 기초
- [ ]  10. `system_env_variables` — 환경 변수
- [ ]  11. `system_path_variable` — PATH
- [ ]  12. `system_pipe_redirect` — 파이프와 리다이렉션
- [ ]  13. `system_grep` — grep
- [ ]  14. `system_find` — find
- [ ]  15. `system_sed_awk` — sed와 awk
- [ ]  16. `system_cat_less_tail` — cat·less·tail
- [ ]  17. `system_sort_uniq_wc` — sort·uniq·wc
- [ ]  18. `system_vim` — vim
- [ ]  19. `system_alias` — alias
- [ ]  20. `system_shell_script` — 셸 스크립트
- [ ]  21. `system_exit_code` — 종료 코드
- [ ]  22. `system_history` — 명령 기록
- [ ]  23. `system_man_pages` — 매뉴얼 보기

### B. 사용자와 권한

- [ ]  24. `system_users_groups` — 사용자와 그룹
- [ ]  25. `system_sudo` — sudo
- [ ]  26. `system_passwd_shadow` — passwd와 shadow
- [ ]  27. `system_chmod` — chmod
- [ ]  28. `system_chown` — chown
- [ ]  29. `system_umask` — umask
- [ ]  30. `system_suid` — SUID
- [ ]  31. `system_acl` — ACL
- [ ]  32. `system_selinux_apparmor` — SELinux와 AppArmor
- [ ]  33. `system_useradd` — 사용자 추가와 삭제

### C. 프로세스와 서비스

- [ ]  34. `system_ps_top` — ps와 top
- [ ]  35. `system_kill_signals` — kill과 시그널
- [ ]  36. `system_fg_bg` — 포그라운드와 백그라운드
- [ ]  37. `system_nohup_tmux` — nohup·screen·tmux
- [ ]  38. `system_systemd` — systemd
- [ ]  39. `system_systemctl` — systemctl
- [ ]  40. `system_journalctl` — journalctl
- [ ]  41. `system_unit_file` — 서비스 유닛 파일
- [ ]  42. `system_boot_process` — 부팅 과정
- [ ]  43. `system_zombie_orphan` — 좀비와 고아 프로세스
- [ ]  44. `system_daemon` — 데몬
- [ ]  45. `system_threads` — 스레드와 프로세스
- [ ]  46. `system_context_switch` — 컨텍스트 스위칭
- [ ]  47. `system_cpu_scheduler` — CPU 스케줄링
- [ ]  48. `system_systemd_timers` — systemd 타이머

### D. 메모리와 디스크

- [ ]  49. `system_memory_basics` — 메모리 구조
- [ ]  50. `system_free_command` — 메모리 확인
- [ ]  51. `system_swap` — 스왑
- [ ]  52. `system_oom_killer` — OOM Killer
- [ ]  53. `system_virtual_memory` — 가상 메모리
- [ ]  54. `system_page_cache` — 페이지 캐시
- [ ]  55. `system_df_du` — df와 du
- [ ]  56. `system_partition` — 디스크 파티션
- [ ]  57. `system_mount` — 마운트
- [ ]  58. `system_fstab` — fstab
- [ ]  59. `system_fs_types` — ext4와 xfs
- [ ]  60. `system_lvm` — LVM
- [ ]  61. `system_raid` — RAID
- [ ]  62. `system_inode` — inode
- [ ]  63. `system_iostat` — 디스크 I/O 확인
- [ ]  64. `system_ssd_hdd` — SSD와 HDD
- [ ]  65. `system_rsync_backup` — rsync 백업
- [ ]  66. `system_tar_gzip` — tar와 압축

### E. 네트워크 설정과 서버

- [ ]  67. `system_ip_command` — ip 명령
- [ ]  68. `system_hosts_file` — hosts 파일
- [ ]  69. `system_resolv_conf` — resolv.conf
- [ ]  70. `system_netplan` — netplan
- [ ]  71. `system_ufw` — ufw
- [ ]  72. `system_iptables` — iptables
- [ ]  73. `system_scp_rsync` — scp와 rsync
- [ ]  74. `system_ssh_config` — ssh 설정 파일
- [ ]  75. `system_ssh_tunnel` — SSH 터널
- [ ]  76. `system_nginx` — nginx 기초
- [ ]  77. `system_apache` — Apache 기초
- [ ]  78. `system_nginx_reverse_proxy` — nginx 리버스 프록시

### F. 도구와 소프트웨어 설치

- [ ]  79. `system_dpkg` — dpkg
- [ ]  80. `system_snap` — snap
- [ ]  81. `system_pip_venv` — 파이썬 가상환경
- [ ]  82. `system_make_build` — make와 빌드
- [ ]  83. `system_virtual_machine` — 가상 머신
- [ ]  84. `system_wsl` — WSL

### G. 운영과 점검

- [ ]  85. `system_monitoring` — 서버 모니터링
- [ ]  86. `system_htop` — htop
- [ ]  87. `system_vmstat` — vmstat
- [ ]  88. `system_load_average` — 로드 애버리지
- [ ]  89. `system_logrotate` — logrotate
- [ ]  90. `system_rsyslog` — rsyslog
- [ ]  91. `system_dmesg` — dmesg
- [ ]  92. `system_cron_troubleshooting` — cron이 안 돌 때
- [ ]  93. `system_ntp_timezone` — 시간 동기화
- [ ]  94. `system_locale_encoding` — 로케일과 인코딩
- [ ]  95. `system_ulimit` — ulimit
- [ ]  96. `system_kernel` — 커널
- [ ]  97. `system_kernel_modules` — 커널 모듈
- [ ]  98. `system_windows_task_scheduler` — Windows 작업 스케줄러
- [ ]  99. `system_powershell_basics` — PowerShell 기초
- [ ] 100. `system_windows_registry` — Windows 레지스트리

## 양자 (quantum)

이미 있음 6개 + 새 후보 100개 = **106개**

**✔ 이미 있음:** `quantum_computer` 양자 컴퓨터, `quantum_crypto` 양자와 암호, `quantum_qubit` 큐비트, `quantum_algorithm` 양자 알고리즘, `quantum_error` 오류 정정, `quantum_application` 응용


### A. 양자역학 기초

- [ ]   7. `quantum_superposition` — 중첩
- [ ]   8. `quantum_entanglement` — 얽힘
- [ ]   9. `quantum_measurement` — 측정
- [ ]  10. `quantum_bloch_sphere` — 블로흐 구
- [ ]  11. `quantum_state_vector` — 상태 벡터
- [ ]  12. `quantum_probability_amplitude` — 확률 진폭
- [ ]  13. `quantum_interference` — 간섭
- [ ]  14. `quantum_no_cloning` — 복제 불가 정리
- [ ]  15. `quantum_decoherence` — 결어긋남
- [ ]  16. `quantum_uncertainty` — 불확정성 원리
- [ ]  17. `quantum_wave_function` — 파동함수
- [ ]  18. `quantum_spin` — 스핀
- [ ]  19. `quantum_photon` — 광자
- [ ]  20. `quantum_double_slit` — 이중 슬릿 실험
- [ ]  21. `quantum_history` — 양자역학의 역사
- [ ]  22. `quantum_schrodinger_cat` — 슈뢰딩거의 고양이
- [ ]  23. `quantum_tunneling` — 양자 터널링

### B. 수학 기초

- [ ]  24. `quantum_linear_algebra` — 선형대수
- [ ]  25. `quantum_complex_numbers` — 복소수
- [ ]  26. `quantum_dirac_notation` — 디랙 표기법
- [ ]  27. `quantum_tensor_product` — 텐서곱
- [ ]  28. `quantum_unitary` — 유니터리 행렬
- [ ]  29. `quantum_eigenvalue` — 고윳값
- [ ]  30. `quantum_density_matrix` — 밀도 행렬
- [ ]  31. `quantum_born_rule` — 보른 규칙

### C. 게이트와 회로

- [ ]  32. `quantum_gate_x` — X 게이트
- [ ]  33. `quantum_gate_hadamard` — 하다마드 게이트
- [ ]  34. `quantum_gate_pauli` — 파울리 게이트
- [ ]  35. `quantum_gate_phase` — 위상 게이트(S·T)
- [ ]  36. `quantum_gate_rotation` — 회전 게이트
- [ ]  37. `quantum_gate_cnot` — CNOT 게이트
- [ ]  38. `quantum_gate_toffoli` — 토폴리 게이트
- [ ]  39. `quantum_gate_swap` — SWAP 게이트
- [ ]  40. `quantum_universal_gates` — 보편 게이트 집합
- [ ]  41. `quantum_circuit_reading` — 양자 회로 읽기
- [ ]  42. `quantum_circuit_depth` — 회로 깊이
- [ ]  43. `quantum_bell_state` — 벨 상태
- [ ]  44. `quantum_ghz_state` — GHZ 상태
- [ ]  45. `quantum_teleportation` — 양자 텔레포테이션
- [ ]  46. `quantum_superdense_coding` — 초밀 부호화
- [ ]  47. `quantum_reversible_computing` — 가역 계산
- [ ]  48. `quantum_oracle` — 오라클

### D. 알고리즘

- [ ]  49. `quantum_deutsch_jozsa` — 도이치-조사 알고리즘
- [ ]  50. `quantum_bernstein_vazirani` — 번스타인-바지라니
- [ ]  51. `quantum_simon` — 사이먼 알고리즘
- [ ]  52. `quantum_qft` — 양자 푸리에 변환
- [ ]  53. `quantum_phase_estimation` — 위상 추정
- [ ]  54. `quantum_shor_detail` — 쇼어 알고리즘 자세히
- [ ]  55. `quantum_grover_detail` — 그로버 알고리즘 자세히
- [ ]  56. `quantum_amplitude_amplification` — 진폭 증폭
- [ ]  57. `quantum_vqe` — VQE
- [ ]  58. `quantum_qaoa` — QAOA
- [ ]  59. `quantum_hhl` — HHL
- [ ]  60. `quantum_qml` — 양자 머신러닝
- [ ]  61. `quantum_quantum_walk` — 양자 걷기
- [ ]  62. `quantum_complexity_bqp` — BQP 복잡도
- [ ]  63. `quantum_np_vs_bqp` — NP와 BQP
- [ ]  64. `quantum_classical_simulation_limit` — 고전 시뮬레이션의 한계

### E. 하드웨어

- [ ]  65. `quantum_superconducting` — 초전도 큐비트
- [ ]  66. `quantum_trapped_ion` — 이온 트랩
- [ ]  67. `quantum_photonic` — 광자 방식
- [ ]  68. `quantum_neutral_atom` — 중성 원자
- [ ]  69. `quantum_spin_qubit` — 반도체 스핀 큐비트
- [ ]  70. `quantum_topological` — 위상 큐비트
- [ ]  71. `quantum_dilution_refrigerator` — 희석 냉동기
- [ ]  72. `quantum_control_electronics` — 제어 전자장치
- [ ]  73. `quantum_coherence_time` — T1과 T2
- [ ]  74. `quantum_gate_fidelity` — 게이트 충실도
- [ ]  75. `quantum_connectivity` — 큐비트 연결성
- [ ]  76. `quantum_transpilation` — 트랜스파일
- [ ]  77. `quantum_benchmarks` — 양자 부피와 벤치마크
- [ ]  78. `quantum_annealing_detail` — 양자 어닐링 자세히
- [ ]  79. `quantum_analog_simulators` — 아날로그 양자 시뮬레이터

### F. 소프트웨어

- [ ]  80. `quantum_qiskit` — Qiskit
- [ ]  81. `quantum_cirq` — Cirq
- [ ]  82. `quantum_pennylane` — PennyLane
- [ ]  83. `quantum_openqasm` — OpenQASM
- [ ]  84. `quantum_simulators` — 양자 시뮬레이터 종류
- [ ]  85. `quantum_noise_models` — 노이즈 모델
- [ ]  86. `quantum_error_mitigation` — 오류 완화
- [ ]  87. `quantum_cloud_access` — 클라우드로 양자 컴퓨터 쓰기
- [ ]  88. `quantum_hybrid_workflow` — 하이브리드 워크플로
- [ ]  89. `quantum_statevector_limits` — 시뮬레이션 메모리 한계

### G. 오류 정정·통신·응용

- [ ]  90. `quantum_repetition_code` — 반복 부호
- [ ]  91. `quantum_stabilizer_code` — 스태빌라이저 코드
- [ ]  92. `quantum_surface_code_detail` — 표면 코드 자세히
- [ ]  93. `quantum_logical_qubit` — 논리 큐비트
- [ ]  94. `quantum_threshold_theorem` — 임계값 정리
- [ ]  95. `quantum_qkd_bb84` — 양자 키 분배(BB84)
- [ ]  96. `quantum_pqc_standards` — 양자내성암호 표준
- [ ]  97. `quantum_harvest_now_decrypt_later` — 지금 수집 나중에 해독
- [ ]  98. `quantum_quantum_random` — 양자 난수
- [ ]  99. `quantum_quantum_sensing` — 양자 센싱
- [ ] 100. `quantum_quantum_communication` — 양자 통신망
- [ ] 101. `quantum_quantum_internet` — 양자 인터넷
- [ ] 102. `quantum_quantum_chemistry` — 양자 화학
- [ ] 103. `quantum_quantum_materials` — 양자 재료 시뮬레이션
- [ ] 104. `quantum_quantum_optimization` — 최적화 응용
- [ ] 105. `quantum_drug_discovery` — 신약 개발
- [ ] 106. `quantum_advantage_claims` — 양자 우위 논쟁

## 데이터베이스 (database)

이미 있음 0개 + 새 후보 57개 = **57개**


### A. SQL 기초

- [x]   1. `database_db_basics` — 데이터베이스란
- [ ]   2. `database_rdbms` — 관계형 데이터베이스
- [ ]   3. `database_table_row_column` — 테이블·행·열
- [ ]   4. `database_primary_key` — 기본 키
- [ ]   5. `database_foreign_key` — 외래 키
- [ ]   6. `database_data_types` — 데이터 타입
- [ ]   7. `database_null_handling` — NULL 다루기
- [x]   8. `database_sql_basics` — SQL 기초
- [ ]   9. `database_select` — SELECT
- [ ]  10. `database_where_order` — WHERE와 ORDER BY
- [ ]  11. `database_insert_update_delete` — INSERT·UPDATE·DELETE
- [ ]  12. `database_group_by_having` — GROUP BY와 HAVING
- [ ]  13. `database_aggregate` — 집계 함수
- [x]  14. `database_join` — JOIN
- [ ]  15. `database_subquery` — 서브쿼리
- [ ]  16. `database_union` — UNION
- [ ]  17. `database_view` — 뷰
- [ ]  18. `database_window_function` — 윈도우 함수

### B. 설계

- [ ]  19. `database_normalization` — 정규화
- [ ]  20. `database_denormalization` — 반정규화
- [ ]  21. `database_erd` — ERD
- [ ]  22. `database_schema_design` — 스키마 설계
- [ ]  23. `database_constraints` — 제약 조건
- [ ]  24. `database_relationships` — 1:N과 N:M 관계
- [ ]  25. `database_soft_delete` — 논리 삭제
- [ ]  26. `database_naming_rules` — 이름 규칙

### C. 성능

- [x]  27. `database_index` — 인덱스
- [ ]  28. `database_btree` — B-Tree
- [ ]  29. `database_explain` — EXPLAIN 읽기
- [ ]  30. `database_query_optimization` — 쿼리 최적화
- [ ]  31. `database_n_plus_one` — N+1 문제
- [ ]  32. `database_pagination` — 페이지네이션
- [ ]  33. `database_caching` — 캐싱
- [ ]  34. `database_connection_pool` — 커넥션 풀
- [ ]  35. `database_slow_query` — 슬로우 쿼리

### D. 트랜잭션과 운영

- [ ]  36. `database_transaction` — 트랜잭션
- [ ]  37. `database_acid` — ACID
- [ ]  38. `database_isolation_levels` — 격리 수준
- [ ]  39. `database_lock_deadlock` — 락과 데드락
- [ ]  40. `database_backup_restore` — 백업과 복구
- [ ]  41. `database_replication` — 복제
- [ ]  42. `database_sharding` — 샤딩
- [ ]  43. `database_mysql_basics` — MySQL 기초
- [ ]  44. `database_mysql_users_privileges` — MySQL 사용자와 권한
- [ ]  45. `database_mysql_docker` — Docker로 MySQL 실행

### E. 종류와 확장

- [ ]  46. `database_nosql` — NoSQL
- [ ]  47. `database_redis` — Redis
- [ ]  48. `database_mongodb` — MongoDB
- [ ]  49. `database_postgresql` — PostgreSQL
- [ ]  50. `database_sqlite` — SQLite
- [ ]  51. `database_vector_database` — 벡터 DB
- [ ]  52. `database_cap_theorem` — CAP 정리
- [ ]  53. `database_data_warehouse` — 데이터 웨어하우스
- [ ]  54. `database_orm` — ORM

### F. 보안

- [ ]  55. `database_db_security` — DB 보안
- [ ]  56. `database_encryption_at_rest` — 저장 데이터 암호화
- [ ]  57. `database_audit_log` — 감사 로그

## 프로그래밍 (programming)

이미 있음 0개 + 새 후보 55개 = **55개**


### A. 파이썬 기초

- [ ]   1. `programming_python_basics` — 파이썬 기초
- [ ]   2. `programming_variables_types` — 변수와 타입
- [x]   3. `programming_list_tuple` — 리스트와 튜플
- [x]   4. `programming_dict_set` — 딕셔너리와 집합
- [ ]   5. `programming_string_methods` — 문자열 다루기
- [ ]   6. `programming_f_string` — f-string
- [ ]   7. `programming_conditionals` — 조건문
- [ ]   8. `programming_loops` — 반복문
- [x]   9. `programming_functions` — 함수
- [ ]  10. `programming_args_kwargs` — *args와 **kwargs
- [ ]  11. `programming_scope` — 변수 범위
- [ ]  12. `programming_comprehension` — 컴프리헨션
- [x]  13. `programming_exceptions` — 예외 처리
- [ ]  14. `programming_file_io` — 파일 입출력
- [ ]  15. `programming_modules_packages` — 모듈과 패키지

### B. 파이썬 심화

- [ ]  16. `programming_class_object` — 클래스와 객체
- [ ]  17. `programming_inheritance` — 상속
- [ ]  18. `programming_dunder_methods` — 특수 메서드
- [ ]  19. `programming_decorators` — 데코레이터
- [ ]  20. `programming_generators` — 제너레이터
- [ ]  21. `programming_iterators` — 이터레이터
- [ ]  22. `programming_context_manager` — with와 컨텍스트 매니저
- [ ]  23. `programming_type_hints` — 타입 힌트
- [ ]  24. `programming_dataclass` — dataclass
- [ ]  25. `programming_async_await` — async와 await
- [ ]  26. `programming_threading_gil` — 스레드와 GIL
- [ ]  27. `programming_multiprocessing` — 멀티프로세싱
- [ ]  28. `programming_mutable_immutable` — 가변과 불변
- [ ]  29. `programming_copy_deepcopy` — 얕은 복사와 깊은 복사
- [ ]  30. `programming_json_handling` — JSON 다루기
- [ ]  31. `programming_regex` — 정규 표현식
- [ ]  32. `programming_datetime` — 날짜와 시간

### C. 개발 습관

- [ ]  33. `programming_unit_test` — 단위 테스트
- [ ]  34. `programming_pytest` — pytest
- [ ]  35. `programming_debugging` — 디버깅
- [ ]  36. `programming_logging_module` — logging 모듈
- [ ]  37. `programming_pep8` — PEP 8
- [ ]  38. `programming_refactoring` — 리팩터링
- [ ]  39. `programming_docstring` — 주석과 docstring
- [ ]  40. `programming_reading_errors` — 에러 메시지 읽기
- [ ]  41. `programming_requirements_txt` — requirements.txt
- [ ]  42. `programming_project_structure` — 프로젝트 구조

### D. 설계 원칙

- [ ]  43. `programming_oop_principles` — 객체지향 4대 특징
- [ ]  44. `programming_solid` — SOLID
- [ ]  45. `programming_design_patterns` — 디자인 패턴 개요
- [ ]  46. `programming_separation_of_concerns` — 관심사 분리
- [ ]  47. `programming_dry_kiss_yagni` — DRY·KISS·YAGNI
- [ ]  48. `programming_api_design` — API 설계
- [ ]  49. `programming_rest_vs_graphql` — REST와 GraphQL

### E. 다른 언어

- [ ]  50. `programming_javascript_basics` — 자바스크립트 기초
- [ ]  51. `programming_typescript_intro` — 타입스크립트 소개
- [ ]  52. `programming_java_basics` — 자바 기초
- [ ]  53. `programming_go_intro` — Go 소개
- [ ]  54. `programming_rust_intro` — Rust 소개
- [ ]  55. `programming_compiled_vs_interpreted` — 컴파일과 인터프리터

## 알고리즘 (algorithm)

이미 있음 0개 + 새 후보 53개 = **53개**


### A. 분석 기초

- [x]   1. `algorithm_time_complexity` — 시간 복잡도
- [ ]   2. `algorithm_big_o` — 빅오 표기
- [ ]   3. `algorithm_space_complexity` — 공간 복잡도
- [ ]   4. `algorithm_amortized_analysis` — 상각 분석
- [ ]   5. `algorithm_recursion` — 재귀

### B. 자료구조

- [ ]   6. `algorithm_array` — 배열
- [ ]   7. `algorithm_linked_list` — 연결 리스트
- [ ]   8. `algorithm_stack` — 스택
- [ ]   9. `algorithm_queue` — 큐
- [ ]  10. `algorithm_deque` — 덱
- [x]  11. `algorithm_hash_table` — 해시 테이블
- [ ]  12. `algorithm_hash_collision` — 해시 충돌
- [ ]  13. `algorithm_set_map` — 집합과 맵
- [ ]  14. `algorithm_heap` — 힙
- [ ]  15. `algorithm_priority_queue` — 우선순위 큐
- [ ]  16. `algorithm_tree_basics` — 트리
- [ ]  17. `algorithm_binary_search_tree` — 이진 탐색 트리
- [ ]  18. `algorithm_balanced_tree` — AVL과 레드블랙 트리
- [ ]  19. `algorithm_trie` — 트라이
- [ ]  20. `algorithm_graph_basics` — 그래프
- [ ]  21. `algorithm_adjacency` — 인접 행렬과 인접 리스트
- [ ]  22. `algorithm_union_find` — 유니온 파인드
- [ ]  23. `algorithm_segment_tree` — 세그먼트 트리

### C. 정렬과 탐색

- [ ]  24. `algorithm_bubble_sort` — 버블 정렬
- [ ]  25. `algorithm_selection_insertion` — 선택·삽입 정렬
- [ ]  26. `algorithm_merge_sort` — 병합 정렬
- [ ]  27. `algorithm_quick_sort` — 퀵 정렬
- [ ]  28. `algorithm_heap_sort` — 힙 정렬
- [ ]  29. `algorithm_counting_sort` — 계수 정렬
- [ ]  30. `algorithm_sort_stability` — 정렬의 안정성
- [x]  31. `algorithm_binary_search` — 이진 탐색
- [ ]  32. `algorithm_two_pointers` — 투 포인터
- [ ]  33. `algorithm_sliding_window` — 슬라이딩 윈도우
- [ ]  34. `algorithm_prefix_sum` — 누적 합

### D. 그래프와 풀이 방식

- [x]  35. `algorithm_bfs` — BFS
- [ ]  36. `algorithm_dfs` — DFS
- [ ]  37. `algorithm_dijkstra` — 다익스트라
- [ ]  38. `algorithm_bellman_ford` — 벨만-포드
- [ ]  39. `algorithm_floyd_warshall` — 플로이드-워셜
- [ ]  40. `algorithm_mst` — 최소 신장 트리
- [ ]  41. `algorithm_topological_sort` — 위상 정렬
- [ ]  42. `algorithm_dp_basics` — 동적 계획법
- [ ]  43. `algorithm_dp_knapsack` — 배낭 문제
- [ ]  44. `algorithm_dp_lcs` — LCS
- [ ]  45. `algorithm_greedy` — 그리디
- [ ]  46. `algorithm_divide_conquer` — 분할 정복
- [ ]  47. `algorithm_backtracking` — 백트래킹
- [ ]  48. `algorithm_bit_manipulation` — 비트 연산
- [ ]  49. `algorithm_string_matching` — 문자열 검색(KMP)

### E. 문제 풀이

- [ ]  50. `algorithm_coding_test_strategy` — 코딩 테스트 전략
- [ ]  51. `algorithm_edge_cases` — 예외 케이스 점검
- [ ]  52. `algorithm_problem_patterns` — 문제 유형 보는 법
- [ ]  53. `algorithm_p_vs_np` — P와 NP

## 클라우드 (cloud)

이미 있음 0개 + 새 후보 49개 = **49개**


### A. 클라우드 개념

- [x]   1. `cloud_cloud_basics` — 클라우드란
- [ ]   2. `cloud_iaas_paas_saas` — IaaS·PaaS·SaaS
- [ ]   3. `cloud_deployment_models` — 퍼블릭·프라이빗·하이브리드
- [ ]   4. `cloud_shared_responsibility` — 공동 책임 모델
- [ ]   5. `cloud_regions_az` — 리전과 가용 영역
- [ ]   6. `cloud_scalability` — 확장성(수직·수평)
- [ ]   7. `cloud_high_availability` — 고가용성
- [ ]   8. `cloud_fault_tolerance` — 장애 내성
- [ ]   9. `cloud_cost_model` — 비용 구조와 과금
- [ ]  10. `cloud_free_tier` — 무료 한도와 주의점
- [ ]  11. `cloud_well_architected` — Well-Architected 원칙

### B. AWS 컴퓨팅과 저장

- [ ]  12. `cloud_aws_overview` — AWS 개요
- [x]  13. `cloud_ec2` — EC2
- [ ]  14. `cloud_ami_instance_types` — AMI와 인스턴스 유형
- [ ]  15. `cloud_autoscaling` — 오토 스케일링
- [ ]  16. `cloud_elb` — 로드 밸런서(ELB)
- [ ]  17. `cloud_lambda` — Lambda
- [ ]  18. `cloud_serverless` — 서버리스
- [ ]  19. `cloud_ecs_fargate` — ECS와 Fargate
- [x]  20. `cloud_s3` — S3
- [ ]  21. `cloud_s3_storage_classes` — S3 스토리지 클래스
- [ ]  22. `cloud_ebs_efs` — EBS와 EFS
- [ ]  23. `cloud_archive_storage` — 아카이브 스토리지
- [ ]  24. `cloud_cloudfront` — CloudFront

### C. 네트워크·보안·DB

- [ ]  25. `cloud_vpc` — VPC
- [ ]  26. `cloud_cloud_subnets` — 퍼블릭·프라이빗 서브넷
- [ ]  27. `cloud_security_group` — 보안 그룹
- [ ]  28. `cloud_network_acl` — 네트워크 ACL
- [ ]  29. `cloud_route53` — Route 53
- [x]  30. `cloud_iam_basics` — IAM
- [ ]  31. `cloud_iam_roles` — 역할과 정책
- [ ]  32. `cloud_kms` — KMS
- [ ]  33. `cloud_rds` — RDS
- [ ]  34. `cloud_dynamodb` — DynamoDB
- [ ]  35. `cloud_elasticache` — ElastiCache
- [ ]  36. `cloud_api_gateway` — API Gateway
- [ ]  37. `cloud_sqs_sns` — SQS와 SNS

### D. 운영과 비용

- [ ]  38. `cloud_cloudwatch` — CloudWatch
- [ ]  39. `cloud_cloudtrail` — CloudTrail
- [ ]  40. `cloud_budgets_alarms` — 예산과 알림
- [ ]  41. `cloud_tagging` — 태그 관리
- [ ]  42. `cloud_backup_dr` — 백업과 재해 복구
- [ ]  43. `cloud_multi_region` — 멀티 리전
- [ ]  44. `cloud_cost_optimization` — 비용 최적화
- [ ]  45. `cloud_billing_surprises` — 예상 밖 요금 막기

### E. 다른 클라우드

- [ ]  46. `cloud_azure_overview` — Azure 개요
- [ ]  47. `cloud_gcp_overview` — GCP 개요
- [ ]  48. `cloud_multi_cloud` — 멀티 클라우드
- [ ]  49. `cloud_cloud_migration` — 클라우드 이전

## 데브옵스 (devops)

이미 있음 0개 + 새 후보 46개 = **46개**


### A. 버전 관리

- [x]   1. `devops_git_basics` — Git 기초
- [ ]   2. `devops_git_branch` — Git 브랜치
- [ ]   3. `devops_git_merge_rebase` — merge와 rebase
- [ ]   4. `devops_git_conflict` — 충돌 해결
- [ ]   5. `devops_git_commit_message` — 커밋 메시지 쓰기
- [ ]   6. `devops_git_undo` — 되돌리기(reset·revert)
- [ ]   7. `devops_git_stash` — stash
- [ ]   8. `devops_git_tags` — 태그와 릴리스
- [ ]   9. `devops_gitignore` — .gitignore
- [ ]  10. `devops_github` — GitHub
- [ ]  11. `devops_pull_request` — 풀 리퀘스트와 코드 리뷰
- [ ]  12. `devops_github_actions` — GitHub Actions
- [ ]  13. `devops_branching_strategy` — 브랜치 전략

### B. 컨테이너

- [x]  14. `devops_docker_basics` — Docker란
- [x]  15. `devops_docker_image_container` — 이미지와 컨테이너
- [ ]  16. `devops_dockerfile` — Dockerfile
- [ ]  17. `devops_docker_layers` — 이미지 레이어와 캐시
- [ ]  18. `devops_docker_volume` — Docker 볼륨
- [ ]  19. `devops_docker_network` — Docker 네트워크
- [ ]  20. `devops_docker_compose` — Docker Compose
- [ ]  21. `devops_docker_registry` — 레지스트리와 Docker Hub
- [ ]  22. `devops_docker_security` — Docker 보안 기본
- [ ]  23. `devops_docker_logs_debug` — 컨테이너 로그와 디버깅
- [ ]  24. `devops_vm_vs_container` — VM과 컨테이너 비교
- [ ]  25. `devops_kubernetes_overview` — 쿠버네티스 개요
- [ ]  26. `devops_pods_deployments` — 파드와 디플로이먼트

### C. 자동화와 배포

- [x]  27. `devops_ci_cd` — CI/CD
- [ ]  28. `devops_build_pipeline` — 빌드 파이프라인
- [ ]  29. `devops_testing_in_ci` — CI에서 테스트
- [ ]  30. `devops_blue_green` — 블루-그린 배포
- [ ]  31. `devops_canary` — 카나리 배포
- [ ]  32. `devops_rollback` — 롤백
- [ ]  33. `devops_env_file` — .env와 환경 설정
- [ ]  34. `devops_config_management` — 설정 관리
- [ ]  35. `devops_secrets_in_ci` — CI의 비밀 값
- [ ]  36. `devops_infrastructure_as_code` — IaC
- [ ]  37. `devops_terraform` — Terraform 기초
- [ ]  38. `devops_ansible` — Ansible 기초

### D. 운영 문화

- [ ]  39. `devops_monitoring_alerting` — 모니터링과 알림
- [ ]  40. `devops_observability` — 관측 가능성(로그·메트릭·트레이스)
- [ ]  41. `devops_prometheus_grafana` — Prometheus와 Grafana
- [ ]  42. `devops_sre_slo` — SLI·SLO·SLA
- [ ]  43. `devops_incident_postmortem` — 장애 회고
- [ ]  44. `devops_on_call` — 온콜
- [ ]  45. `devops_twelve_factor` — 12 Factor 앱
- [ ]  46. `devops_semantic_versioning` — 유의적 버전
