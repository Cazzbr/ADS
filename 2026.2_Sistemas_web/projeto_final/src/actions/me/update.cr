class Me::Update < BrowserAction
  put "/me" do
    UpdateUserName.update(current_user, params) do |operation, _|
      if operation.saved?
        flash.success = "Seu nome foi atualizado com sucesso!"
        redirect to: Me::Show
      else
        flash.failure = "Não foi possível atualizar seu nome"
        html EditPage, operation: operation
      end
    end
  end
end
