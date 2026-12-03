class SignIns::Delete < BrowserAction
  delete "/sign_out" do
    sign_out
    flash.info = "Você foi desconectado"
    redirect to: Home::Index
  end
end
