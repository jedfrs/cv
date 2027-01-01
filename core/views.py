from django.shortcuts import render

# Index page definition
def index(request):
    # First section of the page
    profile = {
        'name': 'Jesús Flores',
        'role_en': 'SysAdmin & Network Manager',
        'role_es': 'Administrador de Sistemas y Redes',
        'avatar_url': 'img/profile.jpg',  # Change this value with your own. Eg: 'img/profile.jpg'
    }

    # Add your sections and their values inside here, each as a dictionary item
    timeline_items = [
        {
            'id': 'about',
            'title_en': 'About Me',
            'title_es': 'Sobre Mí',
            'desc_en': 'Tech enthusiast. Passionate about working with computers, analyzing processes, planning workflows, and exploring new technologies. Professionally, focused on automation, systems integration, and network-based resource access. Accustomed to working alone or in diverse, committed teams. Dedicated to continuous improvement and constant learning.',
            'desc_es': 'Entusiasta de la tecnología. Apasionado del trabajo con ordenadores, el análisis de procesos, la planificación de flujos de trabajo y la exploración de nuevas tecnologías. En lo profesional: Enfocado a la automatización, la integración de sistemas y el acceso a recursos a través de la red. Acostumbrado a trabajar solo o en equipos diversos y comprometidos. Dedicado a la mejora continua y el aprendizaje constante.',
            'img_placeholder': '[Image / Avatar]',
            'img_url': 'img/avatar.jpg',
        },
        {
            'id': 'stack',
            'title_en': 'Tech Stack',
            'title_es': 'Tecnologías',
            'desc_en': 'Experience working with programming languages such as Python, Visual Basic, and Java; frameworks like LangGraph, PydanticAI, and CrewAI for agent development; cloud platforms including Google Cloud Platform and Amazon Web Services for deploying cloud-based solutions; and the administration of Windows and Linux environments to deliver digital services to end users.',
            'desc_es': 'Experiencia trabajando con lenguajes de programación como Python, Visual Basic y Java; frameworks como Langraph, PydanticAI y CrewAI para desarrollo de agentes; plataformas en la nube que incluyen Google Cloud Platform y Amazon Web Services para despliegue de soluciones; y gestión de entornos Windows y Linux para entregar servicios digitales a usuarios finales.',
            'img_placeholder': '[Image / Stack]',
            'img_url': 'img/stack.jpg',
        },
        {
            'id': 'education',
            'title_en': 'Education',
            'title_es': 'Educación',
            'desc_en': 'Qualified as an accounting technician, with a background in accounting from secondary and high school, complemented by university-level studies in Information and Communication Technologies. This interdisciplinary approach facilitated the implementation and management of business software for local companies.',
            'desc_es': 'Diplomado como técnico contable gracias a estudios en contabilidad durante la secundaria y preparatoria y estudios en Tecnologías de la Información y la Comunicación de nivel universitario. Un enfoque interdisciplinario que facilitó la implementación y administración de software de negocios en empresas locales.',
            'img_placeholder': '[Image / Project]',
            'img_url': 'img/education.jpg',
        },
        {
            'id': 'work',
            'title_en': 'Work Experience',
            'title_es': 'Experiencia laboral',
            'desc_en': 'During my university studies, I started offering tech support and developing custom software for local businesses. In the mid-2010s, secured a position in the sales department of a large local corporation. Some time later, returned to the technology sector, working as a nationwide contractor coordinating network installation teams. Toward the end of that same decade, took on a role as an IT manager, consolidating the skills I had gained over more than a decade of professional experience. Following the COVID-19 health crisis, I decided to return to independent work to explore the design and implementation of solutions, utilizing a broader range of technologies to cover a wider spectrum of industrial sectors.',
            'desc_es': 'Durante mis estudios universitarios, empecé a ofrecer soporte técnico y a desarrollar software a la medida para empresas locales. A mediados de la década de 2010, conseguí un puesto en el área de ventas de una importante corporación local. Tiempo después, regresé al sector tecnológico trabajando como contratista a nivel nacional, coordinando equipos de instalación de redes. Hacia finales de esa misma década, ocupé un cargo como gerente de TI, consolidando las habilidades adquiridas a lo largo de más de diez años de trayectoria profesional. Tras la emergencia sanitaria por COVID-19, decidí volver a trabajar de forma independiente para explorar el diseño e implementación de soluciones, empleando un mayor abanico de tecnologías para abarcar una gama más amplia de sectores industriales.',
            'img_placeholder': '[Image / Project]',
            'img_url': 'img/work.jpg',
        },
    ]

    # Where is the footer you ask? Hardcoded inside the html files

    return render(request, 'core/index.html', {
        'profile': profile,
        'timeline_items': timeline_items
    })

# Harvard CV page definition
def cv_view(request):
    # Change these values for your personal ones
    cv_data = {
        'name': 'JESÚS FLORES',
        'role_en': 'SYSADMIN & NETWORK MANAGER',
        'role_es': 'ADMINISTRADOR DE SISTEMAS Y REDES',
        'links': [
            {'label': 'github.com/jedfrs', 'url': 'https://github.com/jedfrs'},
            {'label': 'credly.com/users/jedfrs', 'url': 'https://credly.com/users/jedfrs'},
            {'label': 'jedfrs@outlook.com', 'url': 'mailto:jedfrs@outlook.com'},
        ],
        # Skills are divided across three columns, add or remove at will
        'skills_columns': [
            [
                {'en': 'Critical Thinking', 'es': 'Pensamiento Crítico', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Problem Solving', 'es': 'Resolución de Problemas', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Troubleshooting', 'es': 'Solución de Errores', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Collaboration', 'es': 'Colaboración', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Leadership', 'es': 'Liderazgo', 'url': 'https://www.credly.com/users/jedfrs/skills'},
            ],
            [
                {'en': 'Network Design', 'es': 'Diseño de Redes', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Cloud Computing', 'es': 'Computación en la Nube', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Cybersecurity', 'es': 'Ciberseguridad', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Artificial Intelligence', 'es': 'Inteligencia Artificial', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Project Management', 'es': 'Gestión de Proyectos', 'url': 'https://www.credly.com/users/jedfrs/skills'},
            ],
            [
                {'en': 'Google Cloud Platform', 'es': 'Google Cloud Platform', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Amazon Web Services', 'es': 'Amazon Web Services', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Python', 'es': 'Python', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'Docker', 'es': 'Docker', 'url': 'https://www.credly.com/users/jedfrs/skills'},
                {'en': 'GitHub', 'es': 'GitHub', 'url': 'https://www.credly.com/users/jedfrs/skills'},
            ],
        ],
        # Each job is a dictionary item. Add or remove at will
        'experience': [
            {
                'role_en': 'IT Consultant',
                'role_es': 'Consultor de TI',
                'company': 'Setelag',
                'period': '2022 - 2024',
                'bullets_en': [
                    'Deployed IT solutions across varied industries at national scale with a success rate of over 90% by effectively conducting requirement analysis, proposal design and negotiation of contracts.'
                ],
                'bullets_es': [
                    'Implementé soluciones de TI en diversas industrias a escala nacional con una tasa de éxito superior al 90%, mediante un análisis efectivo de requerimientos, diseño de propuestas y negociación de contratos.'
                ],
            },
            {
                'role_en': 'IT Manager',
                'role_es': 'Gerente de TI',
                'company': 'Custom & Co, Mex',
                'period': '2017 - 2021',
                'bullets_en': [
                    "Improved the company's IT infrastructure availability into 99% uptime figures, through a cultural shift on its governance and the implementation of more efficient configurations.",
                    'Spearheaded the migration into a new ERP system, tightly collaborating with key stakeholders from different departments and achieving over 50% of custom features integrations.'
                ],
                'bullets_es': [
                    'Mejoré la disponibilidad de la infraestructura de TI de la empresa hasta alcanzar cifras de 99% de tiempo activo, mediante un cambio cultural en su gobernanza y la implementación de configuraciones más eficientes.',
                    'Lideré la migración hacia un nuevo sistema ERP, colaborando estrechamente con partes interesadas clave de distintos departamentos y logrando más del 50% de integraciones de funciones personalizadas.'
                ],
            },
            {
                'role_en': 'Network Technician',
                'role_es': 'Técnico de Redes',
                'company': 'Comercializadora Olhman',
                'period': '2016 - 2017',
                'bullets_en': [
                    'Coordinated the second stage of a structured cabling project with more than 200 endpoints.',
                    'Built and led a small team of network cabling technicians by training and supervising new hires.'
                ],
                'bullets_es': [
                    'Coordiné la segunda etapa de un proyecto de cableado estructurado con más de 200 nodos.',
                    'Formé y lideré un equipo de técnicos de cableado de red mediante la capacitación y supervisión de personal de nuevo ingreso.'
                ],
            },
        ],
        # Each degree is a dictionary item. Add or remove at will
        'education': [
            {
                'institution': 'Universidad Politécnica de Gómez Palacio',
                'degree_en': 'Licenciatura en TICs',
                'degree_es': 'Licenciatura en TICs',
                'period': '2009 - 2012',
                'bullet_en': 'Participated in the VEX Robotics Competition World Championship 2011 (RE-VRC-11-5134)',
                'bullet_es': 'Participación en el Campeonato Mundial de Robótica VEX 2011 (RE-VRC-11-5134)',
            }
        ],
        # Each language is a dictionary item. Add or remove at will
        'languages': [
            {
                'name_en': 'Spanish',
                'name_es': 'Español',
                'detail_en': 'Mother tongue.',
                'detail_es': 'Lengua materna.',
                'level_en': 'Native',
                'level_es': 'Nativo',
            },
            {
                'name_en': 'English',
                'name_es': 'Inglés',
                'detail_en': 'EF SET 76/100, TOEFL ITP 2014 623pts.',
                'detail_es': 'EF SET 76/100, TOEFL ITP 2014 623 pts.',
                'level_en': 'Advanced',
                'level_es': 'Avanzado',
            },
        ],
        # Certs are dictionary items as well, but they are divided in columns like the skills
        'certificates_columns': [
            [
                {
                    'issuer': 'Google',
                    'items': [
                        {'name': 'Cloud Computing Foundations Certificate', 'url': 'https://www.credly.com/badges/ac283a53-21c2-439d-98f2-67c3573898e5/public_url'},
                        {'name': 'Deploy and Secure Serverless APIs with API Gateway', 'url': 'https://www.credly.com/badges/38f20c90-df64-4f11-8b89-eb911127285f/public_url'},
                        {'name': 'Implement DevOps Workflows in Google Cloud', 'url': 'https://www.credly.com/badges/370701fc-5eb2-4e52-b796-211edcf48d58/public_url'},
                        {'name': 'Manage Kubernetes in Google Cloud', 'url': 'https://www.credly.com/badges/87e74eea-6f42-44e0-9856-87e0ce6c73f0/public_url'},
                    ]
                },
                {
                    'issuer': 'Amazon',
                    'items': [
                        {'name': 'AWS Knowledge: Cloud Essentials', 'url': 'https://www.credly.com/badges/96499356-924d-4d03-aca4-ae4b02784d1a/public_url'},
                    ]
                }
            ],
            [
                {
                    'issuer': 'Intel',
                    'items': [
                        {'name': 'Cloud DevOps', 'url': 'https://www.credly.com/badges/49c1891b-14a2-4970-aaf9-f4a18150177f/public_url'},
                    ]
                },
                {
                    'issuer': 'AMD',
                    'items': [
                        {'name': 'ROCm Certified Associate', 'url': 'https://www.credly.com/badges/37fbdf23-3ae5-405d-8044-4489b10ca86b/public_url'},
                        {'name': 'AI Agents 101: Building AI Agents with MCP', 'url': 'https://drive.google.com/file/d/1FfpwJVXhQbqfoMX1iGTu0RMoiLjZptW1/view?usp=sharing'},
                    ]
                },
                {
                    'issuer': 'Cisco',
                    'items': [
                        {'name': 'Linux Essentials', 'url': 'https://www.credly.com/badges/af99d4f9-47e8-4b2c-875a-ebe049b2735d/public_url'},
                        {'name': 'Network Technician', 'url': 'https://www.credly.com/badges/917c1e30-7a27-4979-b914-bbae56fe985e/public_url'},
                        {'name': 'IT Support Specialist', 'url': 'https://www.credly.com/badges/e2684ddc-9fbb-4d7a-8f0b-e0f6fcc8ce6d/public_url'},
                    ]
                },
            ],
            [
                {
                    'issuer': 'IBM',
                    'items': [
                        {'name': 'Web Development with Python', 'url': 'https://www.credly.com/badges/041f2a2e-ed4e-4c9e-baa8-56c66568ca70/public_url'},
                    ]
                },
                {
                    'issuer': 'Microsoft',
                    'items': [
                        {'name': 'Windows Server deployment, configuration, and administration', 'url': 'https://learn.microsoft.com/api/achievements/share/en-us/JessEduardoFloresSalas-4694/UZH5ZLR3?sharingId=63ADA8EBA477D748'},
                        {'name': 'Windows 11 Pro Accreditation 2026', 'url': 'https://learn.microsoft.com/api/achievements/share/en-us/JessEduardoFloresSalas-4694/8MNYAVMW?sharingId=63ADA8EBA477D748'},
                    ]
                },
            ],
        ]
    }
    return render(request, 'core/cv.html', {'cv': cv_data})
