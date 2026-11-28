from app import app, db 
from models import Post, Usuario, Perfil,  Curso
def resetar_e_popular_banco():
    print("Limpando o banco de dados...")
    # 1. Apaga todas as tabelas existentes (limpa o DB)
    db.drop_all()
    
    print("Recriando as tabelas...")
    # 2. Cria as tabelas do zero com a estrutura limpa
    db.create_all()
    
    print("Inserindo dados estáticos de teste...")

    # PASSO 1: Criar os Cursos (Muitos-para-Muitos)
    curso_python = Curso(nome_curso="Python e Flask Avançado")
    curso_web = Curso(nome_curso="Desenvolvimento Web Front-End")
    curso_dados = Curso(nome_curso="Banco de Dados e SQL")

    # PASSO 2: Criar os Usuários e suas relações
    Post
    # --- Usuário 1: Mateus ---
    user_mateus = Usuario(nome="Mateus Both", email="mateus@ifrs.edu.br")
    
    # Relação 1-para-1: Associando o Perfil direto
    user_mateus.perfil = Perfil(biografia="Professor de Sistemas Web no IFRS.")
    
    # Relação 1-para-Muitos: Associando os Posts via lista
    user_mateus.posts = [
        Post(titulo="Iniciando com Flask", corpo="Flask é um micro-framework incrível!"),
        Post(titulo="Entendendo ORM", corpo="O SQLAlchemy facilita muito a vida com SQL.")
    ]
    
    # Relação Muitos-para-Muitos: Matriculando em Cursos (.append)
    user_mateus.cursos.append(curso_python)
    user_mateus.cursos.append(curso_dados)


    # --- Usuário 2: Aline ---
    user_aline = Usuario(nome="Aline Souza", email="aline@outlook.com")
    
    # Relação 1-para-1
    user_aline.perfil = Perfil(biografia="Estudante apaixonada por design e interfaces.")
    
    # Relação 1-para-Muitos
    user_aline.posts = [
        Post(titulo="CSS Grid vs Flexbox", corpo="Uma comparação prática de layouts modernos.")
    ]
    
    # Relação Muitos-para-Muitos
    user_aline.cursos.append(curso_python)
    user_aline.cursos.append(curso_web)


    # --- Usuário 3: Carlos (Sem posts, matriculado em 1 curso) ---
    user_carlos = Usuario(nome="Carlos Eduardo", email="carlos@gmail.com")
    user_carlos.perfil = Perfil(biografia="Entusiasta de Backend.")
    user_carlos.cursos.append(curso_dados)

    # PASSO 3: Salvar tudo no Banco de Dados

    # Como adicionamos os cursos dentro dos usuários, e os perfis/posts também, 
    # basta adicionarmos os objetos principais (ou os cursos) que o SQLAlchemy 
    # descobre o efeito cascata sozinho!
    db.session.add_all([curso_python, curso_web, curso_dados])
    db.session.add_all([user_mateus, user_aline, user_carlos])
    
    # Salva de fato no banco gerando os IDs e preenchendo a tabela 'matriculas'
    db.session.commit()
    print("Banco de dados resetado e populado com sucesso!")

if __name__ == '__main__':
    with app.app_context():
        resetar_e_popular_banco()