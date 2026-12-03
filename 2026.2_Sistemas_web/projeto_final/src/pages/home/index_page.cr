class Home::IndexPage < AuthLayout
  def content
    h1 "Baú"
    span "Guarde seus arquivos, organize em pastas e compartilhe com quem quiser."
    link "Entrar", to: SignIns::New
    link "Cadastrar", to: SignUps::New
  end
end
