class PasswordResetRequests::NewPage < AuthLayout
  needs operation : RequestPasswordReset

  def content
    h1 "Redefina a sua senha"
    render_form(@operation)
  end

  private def render_form(op)
    form_for PasswordResetRequests::Create do
      mount Shared::Field, attribute: op.email, label_text: "E-mail", &.email_input
      submit "Redefina a sua senha", flow_id: "request-password-reset-button"
    end
  end
end
