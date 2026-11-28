# Content of the personal site, in English and Vietnamese. Source: the author's CV.
# Left out on purpose: phone, address, birth year, email, and customer names.
SITE = 'https://quangnguyen-98.github.io'
LI = 'https://www.linkedin.com/in/quangnguyen4298/'
GH = 'https://github.com/quangnguyen-98'

SKILLS = {  # label key -> (en label, vi label, value)
    'lang': ('Languages', 'Ngôn ngữ', 'TypeScript, JavaScript, Go, Python, C#'),
    'backend': ('Backend', 'Backend', 'Node.js (NestJS, Express), Go (Gin), Python (Django, DRF), ASP.NET Core'),
    'frontend': ('Frontend', 'Frontend', 'React, Next.js, Vue 3 (Quasar), Redux, Zustand, Tailwind CSS'),
    'arch': ('Architecture', 'Kiến trúc', 'Microservices, event-driven, serverless, multi-tenant SaaS, RBAC, REST and WebSocket APIs'),
    'data': ('Data and messaging', 'Dữ liệu và hàng đợi', 'PostgreSQL, MySQL, MongoDB, DynamoDB, Redis, RabbitMQ, SQS, Celery'),
    'cloud': ('Cloud', 'Đám mây', 'AWS (Lambda, ECS, API Gateway, SQS, IoT Core, S3), Azure (Container Apps, Functions, Event Hubs, Data Explorer)'),
    'devops': ('DevOps', 'DevOps', 'Docker, Terraform, AWS CDK, Serverless Framework, CloudFormation, GitHub Actions, GitLab CI'),
    'obs': ('Observability', 'Giám sát', 'OpenTelemetry, Grafana LGTM stack, Prometheus, Sentry'),
    'test': ('Testing', 'Kiểm thử', 'Jest, Go testing, Locust, K6'),
    'ai': ('AI-assisted development', 'Phát triển với AI', 'Claude Code, custom skills and project rules, MCP integrations'),
}

DOMAINS = [
    ('Payments', 'Thanh toán', 'Payment gateways, QR and card integration, payment state machines, refunds and cancellation, idempotency, signed webhooks, SFTP and CSV reconciliation, PCI DSS',
     'Cổng thanh toán, tích hợp QR và thẻ, máy trạng thái thanh toán, hoàn tiền và hủy giao dịch, idempotency, webhook có chữ ký, đối soát SFTP và CSV, PCI DSS'),
    ('POS and retail', 'POS và bán lẻ', 'Restaurant, retail and salon POS: orders and bills, combined payments, tax, receipts, appointments, payroll',
     'POS cho nhà hàng, cửa hàng bán lẻ và salon: đơn hàng và hóa đơn, thanh toán kết hợp, thuế, biên lai, lịch hẹn, lương'),
    ('Energy and IoT', 'Năng lượng và IoT', 'Energy management, device telemetry, time-series analytics, solar and battery monitoring, EV charging',
     'Quản lý năng lượng, dữ liệu thiết bị IoT, phân tích chuỗi thời gian, giám sát điện mặt trời và pin, sạc xe điện'),
    ('CRM', 'CRM', 'Lead and member management, class and appointment booking, memberships for franchise businesses',
     'Quản lý khách hàng tiềm năng và hội viên, đặt lớp và lịch hẹn, thẻ thành viên cho chuỗi nhượng quyền'),
]

EXPERIENCE = [
  {
    'company': 'Cloudsky', 'date': ('Sep 2023 – Present', '09/2023 – nay'),
    'role': ('Senior Full-stack Developer', 'Senior Full-stack Developer'),
    'meta': ('Outsourcing company, remote', 'Công ty gia công phần mềm, làm từ xa'),
    'projects': [
      {
        'name': ('POS and payment platform for restaurants and retail in Japan', 'Nền tảng POS và thanh toán cho nhà hàng và bán lẻ tại Nhật'),
        'date': ('Aug 2025 – Present', '08/2025 – nay'), 'team': ('Team of 5', 'Nhóm 5 người'),
        'points': [
          ('Took the platform from prototype to production, building features end to end across a React portal, Go services and Kotlin Android payment terminals.',
           'Đưa nền tảng từ bản mẫu lên môi trường thật, xây dựng tính năng từ đầu đến cuối trên cổng quản trị React, các dịch vụ Go và ứng dụng thanh toán Android bằng Kotlin.'),
          ('Built payment flows for cash, card and QR with idempotent requests, status sync across terminals and receipt printing; extended the gateway’s refund, cancellation and webhook security.',
           'Xây dựng luồng thanh toán tiền mặt, thẻ và QR với yêu cầu idempotent, đồng bộ trạng thái giữa các thiết bị và in biên lai; mở rộng hoàn tiền, hủy giao dịch và bảo mật webhook của cổng thanh toán.'),
          ('Built end-to-end payment tracing with OpenTelemetry and Grafana dashboards, and a PCI DSS-compliant Android logging SDK with a crash-safe write-ahead log.',
           'Xây dựng truy vết thanh toán xuyên suốt bằng OpenTelemetry cùng bảng điều khiển Grafana, và SDK ghi log Android chuẩn PCI DSS với write-ahead log an toàn khi ứng dụng sập.'),
        ],
        'tech': 'React, TypeScript, Go (Gin), PostgreSQL, Redis, Kotlin, AWS (ECS, IoT Core, S3), OpenTelemetry, Grafana',
      },
      {
        'name': ('Energy management (EMS/IoT) platform', 'Nền tảng quản lý năng lượng (EMS/IoT)'),
        'date': ('Aug 2024 – Jul 2025', '08/2024 – 07/2025'), 'team': ('Team of 5', 'Nhóm 5 người'),
        'points': [
          ('Built energy dashboards and time-series APIs on Azure Data Explorer with configurable per-tenant formulas, and delivered EV charging management.',
           'Xây dựng bảng điều khiển năng lượng và API chuỗi thời gian trên Azure Data Explorer với công thức cấu hình theo từng khách thuê, và hoàn thiện quản lý sạc xe điện.'),
          ('Improved API performance with Redis caching, N+1 query removal and pagination, validated with Locust; moved heavy report exports to asynchronous Celery jobs.',
           'Cải thiện hiệu năng API bằng bộ nhớ đệm Redis, loại bỏ truy vấn N+1 và phân trang, kiểm chứng bằng Locust; chuyển các báo cáo nặng sang tác vụ Celery bất đồng bộ.'),
        ],
        'tech': 'Python, Django REST Framework, Celery, PostgreSQL, Redis, Vue 3, Quasar, Azure (Container Apps, Event Hubs, Functions, Data Explorer)',
      },
      {
        'name': ('QR payment platform for trade-fair booths', 'Nền tảng thanh toán QR cho gian hàng hội chợ'),
        'date': ('Jan 2024 – Jul 2024', '01/2024 – 07/2024'), 'team': ('Team of 4', 'Nhóm 4 người'),
        'points': [
          ('As main developer, built the admin portal and the customer payment web app from scratch to production launch, plus the daily transaction report batch with SFTP delivery.',
           'Là lập trình viên chính, xây dựng cổng quản trị và ứng dụng web thanh toán cho khách từ con số không đến khi vận hành, cùng tác vụ báo cáo giao dịch hằng ngày gửi qua SFTP.'),
          ('Resolved admin performance issues with slow-query logging and query optimization, and fixed payment edge cases such as duplicate refunds and timeouts.',
           'Xử lý vấn đề hiệu năng trang quản trị bằng ghi log truy vấn chậm và tối ưu truy vấn, sửa các trường hợp biên của thanh toán như hoàn tiền trùng và quá thời gian.'),
        ],
        'tech': 'Vue 3, Quasar, Python, Django, AWS Lambda, SQS, PostgreSQL, ECS Fargate, AWS CDK',
      },
      {
        'name': ('Corporate gifting platform', 'Nền tảng quà tặng doanh nghiệp'),
        'date': ('Sep 2023 – Dec 2023', '09/2023 – 12/2023'), 'team': None,
        'points': [
          ('Developed company registration, gift code issuance and redemption across the backend and frontend.',
           'Phát triển đăng ký doanh nghiệp, phát hành và đổi mã quà tặng ở cả backend và frontend.'),
        ],
        'tech': 'PHP, Laravel, Vue, Nuxt, PostgreSQL',
      },
    ],
  },
  {
    'company': 'RICH Payment Solutions', 'date': ('Sep 2022 – Aug 2023', '09/2022 – 08/2023'),
    'role': ('Senior Full-stack Developer', 'Senior Full-stack Developer'),
    'meta': ('Product company, remote', 'Công ty sản phẩm, làm từ xa'),
    'projects': [
      {
        'name': ('POS platform for nail salons in the US', 'Nền tảng POS cho các salon làm móng tại Mỹ'),
        'date': None, 'team': ('Team of 10', 'Nhóm 10 người'),
        'points': [
          ('Took the microservice, event-driven platform from development to production launch, refactoring the architecture and designing DynamoDB schemas for new features.',
           'Đưa nền tảng microservice hướng sự kiện từ giai đoạn phát triển lên vận hành, tái cấu trúc kiến trúc và thiết kế lược đồ DynamoDB cho tính năng mới.'),
          ('Optimized critical APIs and introduced a message broker so the system handled about 1,000 requests per second with lower response time and database cost.',
           'Tối ưu các API quan trọng và đưa message broker vào để hệ thống xử lý khoảng 1.000 yêu cầu mỗi giây với thời gian phản hồi và chi phí cơ sở dữ liệu thấp hơn.'),
          ('Built CI/CD pipelines with GitHub Actions and centralized logging; defined coding conventions and onboarded new team members.',
           'Xây dựng CI/CD bằng GitHub Actions và hệ thống log tập trung; đặt quy ước viết mã và hướng dẫn thành viên mới.'),
        ],
        'tech': 'React, Redux, AWS CDK/SAM, Lambda, DynamoDB, GitHub Actions, Sentry',
      },
    ],
  },
  {
    'company': 'TMA Solutions', 'date': ('Jun 2020 – Aug 2022', '06/2020 – 08/2022'),
    'role': ('Full-stack Developer', 'Full-stack Developer'),
    'meta': ('Outsourcing company, onsite', 'Công ty gia công phần mềm, làm tại văn phòng'),
    'projects': [
      {
        'name': ('CRM for a US franchise fitness chain', 'CRM cho một chuỗi phòng tập nhượng quyền tại Mỹ'),
        'date': None, 'team': ('Team of 16', 'Nhóm 16 người'),
        'points': [
          ('Wrote low-level designs and implemented features across a React frontend and a Serverless and ASP.NET Core backend.',
           'Viết thiết kế chi tiết và triển khai tính năng trên frontend React và backend Serverless cùng ASP.NET Core.'),
          ('Reduced latency between microservices, fixed database connection leaks and improved logging.',
           'Giảm độ trễ giữa các microservice, sửa lỗi rò rỉ kết nối cơ sở dữ liệu và cải thiện hệ thống log.'),
          ('Awarded Employee of the Month (March 2022) by the client.',
           'Được khách hàng trao danh hiệu Nhân viên của tháng (03/2022).'),
        ],
        'tech': 'React, Redux, Serverless Framework, ASP.NET Core, MySQL, AWS',
      },
    ],
  },
]

SIDE = [
  {'name': ('Personal tech blog', 'Blog công nghệ cá nhân'), 'date': ('Nov 2023', '11/2023'),
   'text': ('Blog with an admin site and email and web-push notifications, self-hosted with CI/CD and Grafana monitoring.',
            'Blog có trang quản trị và thông báo qua email và web-push, tự vận hành với CI/CD và giám sát bằng Grafana.'),
   'tech': 'Next.js, NestJS, MySQL, Docker, GitLab CI, Grafana LGTM'},
  {'name': ('B2C marketplace', 'Sàn thương mại điện tử B2C'), 'date': ('Sep – Oct 2020', '09 – 10/2020'),
   'text': ('Multi-vendor marketplace with admin, merchant and customer roles, PayPal checkout and real-time chat with shops.',
            'Sàn nhiều người bán với vai trò quản trị, chủ cửa hàng và khách hàng, thanh toán PayPal và chat thời gian thực với cửa hàng.'),
   'tech': 'React, Redux, Express, MongoDB, Socket.io'},
]

EDU = ('Industrial University of Ho Chi Minh City (IUH)', 'Đại học Công nghiệp Thành phố Hồ Chí Minh (IUH)',
       'Software Engineering, 2016 – 2020', 'Kỹ thuật phần mềm, 2016 – 2020')

T = {
  'en': {
    'file': 'index.html', 'path': '/', 'lang': 'en', 'self': 'English', 'other': 'vi',
    'name': 'Nguyen Quang', 'title': 'Nguyen Quang, Senior Full-stack Developer',
    'desc': 'Senior full-stack developer in Vietnam with six years of experience building web, backend and payment systems on AWS and Azure.',
    'skip': 'Skip to content', 'aria_lang': 'Language', 'eyebrow': 'Vietnam', 'role': 'Senior Full-stack Developer',
    'lead': 'Six years of experience building web, backend and payment systems end to end with TypeScript, Go and Python, on AWS and Azure.',
    'about_h': 'Summary',
    'about': ['I build web, backend and payment systems end to end with TypeScript, Go and Python. I currently work on a POS and payment gateway platform for the Japanese market, integrating major QR and card providers.',
              'I have worked on microservices, serverless and event-driven architecture on AWS and Azure, with a focus on reliability, performance and observability. I use AI coding agents under clear project rules and review to ship faster.'],
    'domains_h': 'Domain expertise', 'skills_h': 'Technical skills', 'exp_h': 'Experience', 'side_h': 'Side projects', 'edu_h': 'Education',
    'contact_h': 'Contact', 'contact': 'The best way to reach me is LinkedIn.',
    'foot': '© 2026 Nguyen Quang', 'tech': 'Tech',
    'location': 'Based in Vietnam', 'cta_li': 'Message me on LinkedIn', 'cta_gh': 'See my code on GitHub',
    'present': 'Present', 'nav_h': 'Sections',
    'trace_cap': 'One card payment, traced from the terminal to settlement.',
    'trace': ['Payment terminal', 'Card payment service', 'Payment gateway', 'QR or card provider', 'Webhook to the terminal', 'Settlement files (SFTP)'],
  },
  'vi': {
    'file': 'vi/index.html', 'path': '/vi/', 'lang': 'vi', 'self': 'Tiếng Việt', 'other': 'en',
    'name': 'Nguyễn Quang', 'title': 'Nguyễn Quang, Senior Full-stack Developer',
    'desc': 'Lập trình viên full-stack cấp cao tại Việt Nam, sáu năm kinh nghiệm xây dựng hệ thống web, backend và thanh toán trên AWS và Azure.',
    'skip': 'Bỏ qua, đến nội dung chính', 'aria_lang': 'Ngôn ngữ', 'eyebrow': 'Việt Nam', 'role': 'Senior Full-stack Developer',
    'lead': 'Sáu năm kinh nghiệm xây dựng hệ thống web, backend và thanh toán từ đầu đến cuối bằng TypeScript, Go và Python, trên AWS và Azure.',
    'about_h': 'Tóm tắt',
    'about': ['Tôi xây dựng hệ thống web, backend và thanh toán từ đầu đến cuối bằng TypeScript, Go và Python. Hiện tôi phát triển nền tảng POS và cổng thanh toán cho thị trường Nhật Bản, tích hợp các nhà cung cấp QR và thẻ lớn.',
              'Tôi đã làm việc với kiến trúc microservice, serverless và hướng sự kiện trên AWS và Azure, tập trung vào độ tin cậy, hiệu năng và khả năng quan sát hệ thống. Tôi dùng các AI coding agent theo quy tắc dự án rõ ràng và có kiểm duyệt để làm nhanh hơn.'],
    'domains_h': 'Lĩnh vực chuyên môn', 'skills_h': 'Kỹ năng kỹ thuật', 'exp_h': 'Kinh nghiệm', 'side_h': 'Dự án cá nhân', 'edu_h': 'Học vấn',
    'contact_h': 'Liên hệ', 'contact': 'Cách tốt nhất để liên lạc với tôi là qua LinkedIn.',
    'foot': '© 2026 Nguyễn Quang', 'tech': 'Công nghệ',
    'location': 'Làm việc tại Việt Nam', 'cta_li': 'Nhắn tôi qua LinkedIn', 'cta_gh': 'Xem mã nguồn trên GitHub',
    'present': 'Nay', 'nav_h': 'Các mục',
    'trace_cap': 'Một giao dịch thẻ, được truy vết từ máy thanh toán đến đối soát.',
    'trace': ['Máy thanh toán', 'Dịch vụ thanh toán thẻ', 'Cổng thanh toán', 'Nhà cung cấp QR hoặc thẻ', 'Webhook về máy thanh toán', 'Tệp đối soát (SFTP)'],
  },
}
