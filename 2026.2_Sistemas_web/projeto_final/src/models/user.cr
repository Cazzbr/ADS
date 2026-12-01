class User < BaseModel
  include Carbon::Emailable
  include Authentic::PasswordAuthenticatable

  table do
    column name : String
    column email : String
    column encrypted_password : String
    has_many folders : Folder, foreign_key: :owner_id
  end

  def emailable : Carbon::Address
    Carbon::Address.new(email)
  end
end
