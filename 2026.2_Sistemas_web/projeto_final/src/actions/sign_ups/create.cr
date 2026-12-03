class SignUps::Create < BrowserAction
  include Auth::RedirectSignedInUsers

  post "/sign_up" do
    SignUpUser.create(params) do |operation, user|
      if user
        flash.info = "Obrigado por cadastrar-se"
        sign_in(user)
        redirect to: Home::Index
      else
        flash.info = "Não foi possível acessar sua conta"
        html NewPage, operation: operation
      end
    end
  end
end
