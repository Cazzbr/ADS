class PasswordResetRequests::Create < BrowserAction
  include Auth::RedirectSignedInUsers

  post "/password_reset_requests" do
    RequestPasswordReset.run(params) do |operation, user|
      if user
        PasswordResetRequestEmail.new(user).deliver
        flash.success = "Você deve receber um e-mail com instruções para redefinir sua senha em breve"
        redirect SignIns::New
      else
        html NewPage, operation: operation
      end
    end
  end
end
