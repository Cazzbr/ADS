class StoredFiles::Download < BrowserAction
  get "/stored_files/:stored_file_id/download" do
    stored_file = StoredFileQuery.new.visible_to(current_user).find(stored_file_id)
    file stored_file.disk_path,
      content_type: stored_file.content_type,
      disposition: content_disposition(stored_file.name)
  end

  private def content_disposition(name : String) : String
    ascii = name.gsub(/[^A-Za-z0-9.\- ]/, "_")
    encoded = URI.encode_path_segment(name)
    %(attachment; filename="#{ascii}"; filename*=UTF-8''#{encoded})
  end

end
