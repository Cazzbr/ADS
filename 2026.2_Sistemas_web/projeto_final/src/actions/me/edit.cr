class Me::Edit < BrowserAction
  get "/me/edit" do
    html EditPage, operation: UpdateUserName.new(current_user)
  end
end
