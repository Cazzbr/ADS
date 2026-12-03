class CreateShares::V20261202193616 < Avram::Migrator::Migration::V1
  def migrate
    # Learn about migrations at: https://luckyframework.org/guides/database/migrations
    create table_for(Share) do
      primary_key id : Int64
      add_timestamps
      add_belongs_to stored_file : StoredFile, on_delete: :cascade
      add_belongs_to shared_with : User, on_delete: :cascade
    end
    create_index :shares, [:stored_file_id, :shared_with_id], unique: true
  end

  def rollback
    drop table_for(Share)
  end
end
