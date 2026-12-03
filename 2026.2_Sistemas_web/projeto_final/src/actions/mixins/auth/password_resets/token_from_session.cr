module Auth::PasswordResets::TokenFromSession
  private def token : String
    session.get?(:password_reset_token) || raise "O token para redefinir a senha não foi encontrado na sessão"
  end
end
