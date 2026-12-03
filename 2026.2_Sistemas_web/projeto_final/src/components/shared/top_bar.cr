class Shared::TopBar < BaseComponent
  needs current_user : User?

  def render
    header class: "top-bar" do
      link "Baú", to: Home::Index, class: "brand"
      nav class: "top-nav" do
        if user = current_user
          render_signed_in_user(user)
        else
          link "Entrar", to: SignIns::New
          link "Cadastrar", to: SignUps::New
        end
      end
    end
  end

  private def render_signed_in_user(user : User)
    link "Meus arquivos", to: Folders::Index
    link "Compartilhados comigo", to: SharedWithMe::Index
    link user.name, to: Me::Show, class: "user-link"
    link "Sair", to: SignIns::Delete, flow_id: "sign-out-button"
  end
end
