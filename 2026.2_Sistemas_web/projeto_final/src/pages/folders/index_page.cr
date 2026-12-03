class Folders::IndexPage < MainLayout
  needs folders : FolderQuery
  needs files : StoredFileQuery
  needs operation : CreateFolder
  needs upload_operation : UploadStoredFile
  needs current_folder : Folder?

  def content
    if folder = @current_folder
      if parent_id = folder.parent_id
        link "Voltar", to: Folders::Show.with(parent_id)
      else
        link "Voltar", to: Folders::Index
      end
    end

    h1 @current_folder.try(&.name) || "Meus arquivos"
    render_folder_form(@operation)
    render_upload_form(@upload_operation)
    render_folders
    render_files
  end

  private def render_folder_form(op)
    form_for Folders::Create do
      hidden_input(op.parent_id)
      mount Shared::Field, attribute: op.name, label_text: "Nova pasta", &.text_input
      submit "Criar pasta"
    end
  end

  private def render_upload_form(op)
    form_for StoredFiles::Create, multipart: true do
      hidden_input(op.folder_id)
      mount Shared::Field, attribute: op.upload, label_text: "Enviar arquivo", &.file_input
      submit "Enviar"
    end
  end

  private def render_folders
    ul do
      @folders.each do |folder|
        li class: "folder-item" do
          link folder.name, to: Folders::Show.with(folder.id), class: "folder-name"
          div class: "folder-actions" do
            link "Renomear", to: Folders::Edit.with(folder.id)
            link "Excluir", to: Folders::Delete.with(folder.id), data_confirm: "Excluir a pasta #{folder.name}?"
          end
        end
      end
    end
  end

  private def render_files
    ul do
      @files.each do |file|
        li do
          link file.name, to: StoredFiles::Download.with(file.id)
          text file.size_bytes.humanize_bytes
          link "Compartilhar", to: StoredFiles::Shares::Index.with(file.id)
          link "Excluir", to: StoredFiles::Delete.with(file.id), data_confirm: "Excluir o arquivo: #{file.name}?"
        end
      end
    end
  end
end
