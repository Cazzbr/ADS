class Folders::Index < BrowserAction
  include FolderListing

  get "/folders" do
    render_listing(nil)
  end
end
