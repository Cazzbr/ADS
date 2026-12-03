class SharedWithMe::IndexPage < MainLayout
  needs files : StoredFileQuery

  def content
    h1 "Arquivos compartilhados comigo"
    render_shares
  end

  private def render_shares
    if @files.none?
      span "Nenhum arquivo compartilhado com você"
    else
      ul do
        @files.each do |file|
          li do
            link file.name, to: StoredFiles::Download.with(file.id)
            span file.size_bytes.humanize_bytes
            span file.owner.name
          end
        end
      end
    end
  end
end
