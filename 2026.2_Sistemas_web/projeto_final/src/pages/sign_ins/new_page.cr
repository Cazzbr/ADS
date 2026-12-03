class SignIns::NewPage < AuthLayout
  needs operation : SignInUser

  def content
    h1 "Entrar"
    render_sign_in_form(@operation)
  end

  private def render_sign_in_form(op)
    form_for SignIns::Create do
      sign_in_fields(op)
      submit "Entrar", flow_id: "sign-in-button"
    end
    link "Redefinir a senha", to: PasswordResetRequests::New
    text " | "
    link "Criar conta", to: SignUps::New
  end

  private def sign_in_fields(op)
    mount Shared::Field, attribute: op.email, label_text: "Email", &.email_input(autofocus: "true")
    mount Shared::Field, attribute: op.password, label_text: "Senha", &.password_input
  end
end
