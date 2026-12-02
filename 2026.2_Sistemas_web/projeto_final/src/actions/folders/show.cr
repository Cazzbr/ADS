class Folders::Show < BrowserAction
  include FolderListing

  get "/folders/:folder_id" do
    folder = FolderQuery.new.owned_by(current_user).find(folder_id)
    render_listing(folder)
  end
end
