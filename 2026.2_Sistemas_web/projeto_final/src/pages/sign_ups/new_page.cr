class SignUps::NewPage < AuthLayout
  needs operation : SignUpUser

  def content
    h1 "Criar conta"
    render_sign_up_form(@operation)
  end

  private def render_sign_up_form(op)
    form_for SignUps::Create do
      sign_up_fields(op)
      submit "Criar conta", flow_id: "sign-up-button"
    end
    div class: "form-links" do
      link "Já tem conta?", to: SignIns::New
    end
  end

  private def sign_up_fields(op)
    mount Shared::Field, attribute: op.name, label_text: "Nome", &.text_input(autofocus: "true")
    mount Shared::Field, attribute: op.email, label_text: "Email", &.email_input
    mount Shared::Field, attribute: op.password, label_text: "Senha", &.password_input
    mount Shared::Field, attribute: op.password_confirmation, label_text: "Confirmar Senha", &.password_input
  end
end
