from subprocess import PIPE, STDOUT, run
from sqlalchemy import text
from src.helper.helper import data_pre_processing, Connection
from tests.constants import TEST_DB_STRING


def populate_database_with_desired_jobs(positions):
    try:
        Connection.set_database_string(TEST_DB_STRING)
        with Connection.get_database_connection().connect() as connection:
            for position in positions:
                descrition_processed = data_pre_processing(position["description"])
                connection.execute(
                    text(
                        f"insert into positions (url, description"
                        f", description_full) values ('{position['url']}'"
                        f", '{descrition_processed}', '{position['description_full']}')"
                    )
                )
                connection.commit()
    except Exception:
        raise


def exec_command(params, command, domain="python", sudo=False):
    try:
        cmd = []
        if sudo is True:
            cmd.extend(["sudo"])
        cmd.extend([domain, command])
        if isinstance(params, str):
            params = [params]
        cmd.extend(params)
        result = run(cmd, stdout=PIPE, stderr=STDOUT, encoding="utf-8")
        result.check_returncode()
        return result.stdout.strip()
    except Exception:
        raise


def populate_database_with_thecnical_jobs():
    description1 = "Procuramos um Gerente Sênior de Projetos com experiência em Jira, dashboards e gestão de carreira profissional. Responsável por gerenciar equipes e coordenar projetos complexos."
    description2 = "Desenvolvedor Full Stack com expertise em Python, Java, PostgreSQL e SQL. Experiência com Jira e metodologias ágeis. Trabalhe em projetos desafiadores!"
    description3 = "QA Tester com experiência em Jira, testes automatizados com pytest, Postman e JMeter. Conhecimento em testes de performance e qualidade de software."
    description4 = "Designer UX/UI com experiência em Figma, Adobe XD e prototipagem. Desenvolva interfaces incríveis com conhecimento de design responsivo."
    positions = [
        {
            "url": "www.position1.com",
            "description": description1,
            "description_full": "Procuramos um Gerente Sênior de Projetos com experiência em Jira, dashboards e gestão de carreira profissional. Responsável por gerenciar equipes e coordenar projetos complexos na empresa.",
        },
        {
            "url": "www.position2.com",
            "description": description2,
            "description_full": "Desenvolvedor Full Stack com expertise em Python, Java, PostgreSQL e SQL. Experiência com Jira e metodologias ágeis. Trabalhe em projetos desafiadores e inovadores!",
        },
        {
            "url": "www.position3.com",
            "description": description3,
            "description_full": "QA Tester com experiência em Jira, testes automatizados com pytest, Postman e JMeter. Conhecimento em testes de performance e qualidade de software é essencial.",
        },
        {
            "url": (
                "www.very_loooooooooooooooooooooooooooooooooooooooooooo"
                "ooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong_url.com"
            ),
            "description": description4,
            "description_full": "Designer UX/UI com experiência em Figma, Adobe XD e prototipagem. Desenvolva interfaces incríveis com conhecimento de design responsivo e acessibilidade.",
        },
    ]
    populate_database_with_desired_jobs(positions)
