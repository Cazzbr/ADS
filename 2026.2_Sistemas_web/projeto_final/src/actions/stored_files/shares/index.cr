class StoredFiles::Shares::Index < BrowserAction
  get "/stored_files/:stored_file_id/shares" do
    stored_file = StoredFileQuery.new.owned_by(current_user).find(stored_file_id)
    html IndexPage,
      stored_file: stored_file,
      operation: CreateShare.new(stored_file: stored_file),
      shares: ShareQuery.new.is_file_shared(stored_file).preload_shared_with
  end
end
