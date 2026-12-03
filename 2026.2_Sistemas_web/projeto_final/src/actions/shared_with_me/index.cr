class SharedWithMe::Index < BrowserAction
  get "/shared_with_me" do
    html IndexPage, files: StoredFileQuery.new.shared_with(current_user).preload_owner.name.asc_order
  end
end
