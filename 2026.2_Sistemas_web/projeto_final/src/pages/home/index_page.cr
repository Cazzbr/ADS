class Home::IndexPage < AuthLayout
  def content
    section class: "hero" do
      h1 "Baú"
      para "Guarde seus arquivos, organize em pastas e compartilhe com quem quiser."
      div class: "hero-actions" do
        link "Entrar", to: SignIns::New, class: "button"
        link "Cadastrar", to: SignUps::New, class: "button-secondary"
      end
    end
  end
end
