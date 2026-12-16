-- What the phone's text reader saw on each photo of a receipt (words and their positions,
-- never the photo), kept with the user's receipt so the reading can be replayed when the
-- reader improves. Deleted with the receipt.
alter table receipt add column if not exists reading jsonb;
