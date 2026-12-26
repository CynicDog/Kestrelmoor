-- Written by tools/life_model.py from life/model. Do not edit: change the model and run it again.

-- KMLDG01, Kestrelmoor Life DAC's customer portal and app, on PostgreSQL 16 or later.

CREATE SCHEMA lfdig;

CREATE TABLE lfdig.online_account (
  account_id     bigint       NOT NULL,
  party_no       char(10)     NOT NULL,
  login_name     varchar(120) NOT NULL,
  pwd_hash       varchar(200) NOT NULL,
  mfa_enrolled   boolean      NOT NULL DEFAULT false,
  account_status char(2)      NOT NULL,
  registered_at  timestamptz  NOT NULL,
  last_login_at  timestamptz,
  failed_count   smallint     NOT NULL DEFAULT 0,
  locked_until   timestamptz,
  closed_at      timestamptz,
  CONSTRAINT pk_online_account PRIMARY KEY (account_id),
  CONSTRAINT uq_online_account_party_no UNIQUE (party_no),
  CONSTRAINT uq_online_account_login_name UNIQUE (login_name)
);

CREATE TABLE lfdig.login_event (
  event_id     bigint       NOT NULL,
  occurred_at  timestamptz  NOT NULL,
  account_id   bigint,
  login_result char(2)      NOT NULL,
  client_ip    inet,
  user_agent   varchar(300),
  device_hash  char(64),
  CONSTRAINT pk_login_event PRIMARY KEY (event_id, occurred_at)
) PARTITION BY RANGE (occurred_at);

CREATE TABLE lfdig.web_session (
  token_hash    char(64)    NOT NULL,
  account_id    bigint,
  staff_user_id varchar(10),
  created_at    timestamptz NOT NULL,
  expires_at    timestamptz NOT NULL,
  last_seen_at  timestamptz NOT NULL,
  client_ip     inet,
  CONSTRAINT pk_web_session PRIMARY KEY (token_hash)
);

CREATE TABLE lfdig.id_check (
  check_id     bigint       NOT NULL,
  account_id   bigint,
  party_no     char(10),
  purpose      char(2)      NOT NULL,
  method       char(2)      NOT NULL,
  provider_ref varchar(40),
  result       char(2)      NOT NULL,
  score        numeric(5,2),
  checked_at   timestamptz  NOT NULL,
  CONSTRAINT pk_id_check PRIMARY KEY (check_id)
);

CREATE TABLE lfdig.quote (
  quote_id        bigint        NOT NULL,
  quote_ref       char(10)      NOT NULL,
  account_id      bigint,
  product_code    char(6)       NOT NULL,
  birth_date      date          NOT NULL,
  smoker          boolean       NOT NULL,
  joint_life      boolean       NOT NULL DEFAULT false,
  term_years      smallint,
  pay_frequency   char(2)       NOT NULL,
  monthly_premium numeric(11,2) NOT NULL,
  quote_status    char(2)       NOT NULL,
  utm_source      varchar(40),
  app_no          char(12),
  created_at      timestamptz   NOT NULL,
  expires_at      timestamptz   NOT NULL,
  CONSTRAINT pk_quote PRIMARY KEY (quote_id),
  CONSTRAINT uq_quote_quote_ref UNIQUE (quote_ref)
);

CREATE TABLE lfdig.quote_benefit (
  quote_id        bigint        NOT NULL,
  benefit_code    varchar(12)   NOT NULL,
  sum_assured     numeric(13,2) NOT NULL,
  monthly_premium numeric(11,2) NOT NULL,
  CONSTRAINT pk_quote_benefit PRIMARY KEY (quote_id, benefit_code)
);

CREATE TABLE lfdig.app_draft (
  draft_id     bigint      NOT NULL,
  account_id   bigint      NOT NULL,
  quote_id     bigint,
  product_code char(6)     NOT NULL,
  step         char(2)     NOT NULL,
  answers      jsonb,
  started_at   timestamptz NOT NULL,
  updated_at   timestamptz NOT NULL,
  submitted_at timestamptz,
  expires_at   timestamptz NOT NULL,
  app_no       char(12),
  CONSTRAINT pk_app_draft PRIMARY KEY (draft_id)
);

CREATE TABLE lfdig.e_signature (
  signature_id    bigint      NOT NULL,
  account_id      bigint      NOT NULL,
  purpose         char(2)     NOT NULL,
  document_ref    varchar(40) NOT NULL,
  document_hash   char(64)    NOT NULL,
  signature_level char(3)     NOT NULL,
  otp_verified    boolean     NOT NULL,
  client_ip       inet,
  signed_at       timestamptz NOT NULL,
  CONSTRAINT pk_e_signature PRIMARY KEY (signature_id)
);

CREATE TABLE lfdig.inquiry (
  inquiry_id  bigint        NOT NULL,
  account_id  bigint        NOT NULL,
  category    char(2)       NOT NULL,
  subject     varchar(200)  NOT NULL,
  body        varchar(4000) NOT NULL,
  status      char(2)       NOT NULL,
  created_at  timestamptz   NOT NULL,
  answered_at timestamptz,
  answered_by varchar(10),
  answer      varchar(4000),
  CONSTRAINT pk_inquiry PRIMARY KEY (inquiry_id)
);

CREATE TABLE lfdig.notification (
  notification_id bigint       NOT NULL,
  account_id      bigint       NOT NULL,
  notif_type      char(2)      NOT NULL,
  channel         char(2)      NOT NULL,
  policy_no       char(12),
  title           varchar(200) NOT NULL,
  sent_at         timestamptz  NOT NULL,
  read_at         timestamptz,
  CONSTRAINT pk_notification PRIMARY KEY (notification_id)
);

CREATE TABLE lfdig.notice (
  notice_id    integer       NOT NULL,
  title        varchar(200)  NOT NULL,
  body         varchar(4000) NOT NULL,
  pinned       boolean       NOT NULL DEFAULT false,
  published_at timestamptz   NOT NULL,
  retired_at   timestamptz,
  CONSTRAINT pk_notice PRIMARY KEY (notice_id)
);

CREATE TABLE lfdig.faq (
  faq_id     integer       NOT NULL,
  category   char(2)       NOT NULL,
  question   varchar(500)  NOT NULL,
  answer     varchar(4000) NOT NULL,
  sort_order smallint      NOT NULL,
  active     boolean       NOT NULL DEFAULT true,
  CONSTRAINT pk_faq PRIMARY KEY (faq_id)
);

CREATE TABLE lfdig.product_listing (
  listing_id   integer       NOT NULL,
  product_code char(6)       NOT NULL,
  headline     varchar(200)  NOT NULL,
  summary      varchar(1000) NOT NULL,
  min_age      smallint      NOT NULL,
  max_age      smallint      NOT NULL,
  from_premium numeric(9,2),
  sort_order   smallint      NOT NULL,
  listed_from  date          NOT NULL,
  listed_to    date,
  CONSTRAINT pk_product_listing PRIMARY KEY (listing_id),
  CONSTRAINT uq_product_listing_product_code UNIQUE (product_code)
);

CREATE TABLE lfdig.cookie_consent (
  consent_id     bigint      NOT NULL,
  visitor_hash   char(64)    NOT NULL,
  analytics      boolean     NOT NULL,
  marketing      boolean     NOT NULL,
  policy_version varchar(10) NOT NULL,
  consented_at   timestamptz NOT NULL,
  CONSTRAINT pk_cookie_consent PRIMARY KEY (consent_id)
);

CREATE TABLE lfdig.login_event_y2024m01 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');
CREATE TABLE lfdig.login_event_y2024m02 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-02-01') TO ('2024-03-01');
CREATE TABLE lfdig.login_event_y2024m03 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-03-01') TO ('2024-04-01');
CREATE TABLE lfdig.login_event_y2024m04 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-04-01') TO ('2024-05-01');
CREATE TABLE lfdig.login_event_y2024m05 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-05-01') TO ('2024-06-01');
CREATE TABLE lfdig.login_event_y2024m06 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-06-01') TO ('2024-07-01');
CREATE TABLE lfdig.login_event_y2024m07 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-07-01') TO ('2024-08-01');
CREATE TABLE lfdig.login_event_y2024m08 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-08-01') TO ('2024-09-01');
CREATE TABLE lfdig.login_event_y2024m09 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-09-01') TO ('2024-10-01');
CREATE TABLE lfdig.login_event_y2024m10 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-10-01') TO ('2024-11-01');
CREATE TABLE lfdig.login_event_y2024m11 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-11-01') TO ('2024-12-01');
CREATE TABLE lfdig.login_event_y2024m12 PARTITION OF lfdig.login_event FOR VALUES FROM ('2024-12-01') TO ('2025-01-01');
CREATE TABLE lfdig.login_event_y2025m01 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-01-01') TO ('2025-02-01');
CREATE TABLE lfdig.login_event_y2025m02 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-02-01') TO ('2025-03-01');
CREATE TABLE lfdig.login_event_y2025m03 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-03-01') TO ('2025-04-01');
CREATE TABLE lfdig.login_event_y2025m04 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-04-01') TO ('2025-05-01');
CREATE TABLE lfdig.login_event_y2025m05 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-05-01') TO ('2025-06-01');
CREATE TABLE lfdig.login_event_y2025m06 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-06-01') TO ('2025-07-01');
CREATE TABLE lfdig.login_event_y2025m07 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-07-01') TO ('2025-08-01');
CREATE TABLE lfdig.login_event_y2025m08 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-08-01') TO ('2025-09-01');
CREATE TABLE lfdig.login_event_y2025m09 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-09-01') TO ('2025-10-01');
CREATE TABLE lfdig.login_event_y2025m10 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-10-01') TO ('2025-11-01');
CREATE TABLE lfdig.login_event_y2025m11 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-11-01') TO ('2025-12-01');
CREATE TABLE lfdig.login_event_y2025m12 PARTITION OF lfdig.login_event FOR VALUES FROM ('2025-12-01') TO ('2026-01-01');
CREATE TABLE lfdig.login_event_y2026m01 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');
CREATE TABLE lfdig.login_event_y2026m02 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');
CREATE TABLE lfdig.login_event_y2026m03 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-03-01') TO ('2026-04-01');
CREATE TABLE lfdig.login_event_y2026m04 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-04-01') TO ('2026-05-01');
CREATE TABLE lfdig.login_event_y2026m05 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-05-01') TO ('2026-06-01');
CREATE TABLE lfdig.login_event_y2026m06 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-06-01') TO ('2026-07-01');
CREATE TABLE lfdig.login_event_y2026m07 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-07-01') TO ('2026-08-01');
CREATE TABLE lfdig.login_event_y2026m08 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-08-01') TO ('2026-09-01');
CREATE TABLE lfdig.login_event_y2026m09 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-09-01') TO ('2026-10-01');
CREATE TABLE lfdig.login_event_y2026m10 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-10-01') TO ('2026-11-01');
CREATE TABLE lfdig.login_event_y2026m11 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-11-01') TO ('2026-12-01');
CREATE TABLE lfdig.login_event_y2026m12 PARTITION OF lfdig.login_event FOR VALUES FROM ('2026-12-01') TO ('2027-01-01');
CREATE TABLE lfdig.login_event_default PARTITION OF lfdig.login_event DEFAULT;

CREATE INDEX ix_login_event_account_id ON lfdig.login_event (account_id);
CREATE INDEX ix_web_session_account_id ON lfdig.web_session (account_id);
CREATE INDEX ix_web_session_staff_user_id ON lfdig.web_session (staff_user_id);
CREATE INDEX ix_id_check_account_id ON lfdig.id_check (account_id);
CREATE INDEX ix_id_check_party_no ON lfdig.id_check (party_no);
CREATE INDEX ix_quote_account_id ON lfdig.quote (account_id);
CREATE INDEX ix_quote_product_code ON lfdig.quote (product_code);
CREATE INDEX ix_quote_app_no ON lfdig.quote (app_no);
CREATE INDEX ix_quote_benefit_benefit_code ON lfdig.quote_benefit (benefit_code);
CREATE INDEX ix_app_draft_account_id ON lfdig.app_draft (account_id);
CREATE INDEX ix_app_draft_quote_id ON lfdig.app_draft (quote_id);
CREATE INDEX ix_app_draft_product_code ON lfdig.app_draft (product_code);
CREATE INDEX ix_app_draft_app_no ON lfdig.app_draft (app_no);
CREATE INDEX ix_e_signature_account_id ON lfdig.e_signature (account_id);
CREATE INDEX ix_inquiry_account_id ON lfdig.inquiry (account_id);
CREATE INDEX ix_inquiry_answered_by ON lfdig.inquiry (answered_by);
CREATE INDEX ix_notification_account_id ON lfdig.notification (account_id);
CREATE INDEX ix_notification_policy_no ON lfdig.notification (policy_no);

ALTER TABLE lfdig.web_session ADD CONSTRAINT fk_web_session_account_id FOREIGN KEY (account_id) REFERENCES lfdig.online_account (account_id);
ALTER TABLE lfdig.id_check ADD CONSTRAINT fk_id_check_account_id FOREIGN KEY (account_id) REFERENCES lfdig.online_account (account_id);
ALTER TABLE lfdig.quote ADD CONSTRAINT fk_quote_account_id FOREIGN KEY (account_id) REFERENCES lfdig.online_account (account_id);
ALTER TABLE lfdig.quote_benefit ADD CONSTRAINT fk_quote_benefit_quote_id FOREIGN KEY (quote_id) REFERENCES lfdig.quote (quote_id);
ALTER TABLE lfdig.app_draft ADD CONSTRAINT fk_app_draft_account_id FOREIGN KEY (account_id) REFERENCES lfdig.online_account (account_id);
ALTER TABLE lfdig.app_draft ADD CONSTRAINT fk_app_draft_quote_id FOREIGN KEY (quote_id) REFERENCES lfdig.quote (quote_id);
ALTER TABLE lfdig.e_signature ADD CONSTRAINT fk_e_signature_account_id FOREIGN KEY (account_id) REFERENCES lfdig.online_account (account_id);
ALTER TABLE lfdig.inquiry ADD CONSTRAINT fk_inquiry_account_id FOREIGN KEY (account_id) REFERENCES lfdig.online_account (account_id);
ALTER TABLE lfdig.notification ADD CONSTRAINT fk_notification_account_id FOREIGN KEY (account_id) REFERENCES lfdig.online_account (account_id);

COMMENT ON TABLE lfdig.online_account IS 'Online Account: Portal and app sign-in accounts, one per customer';
COMMENT ON COLUMN lfdig.online_account.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.online_account.party_no IS 'Party Number';
COMMENT ON COLUMN lfdig.online_account.login_name IS 'Login Name';
COMMENT ON COLUMN lfdig.online_account.pwd_hash IS 'Password Hash';
COMMENT ON COLUMN lfdig.online_account.mfa_enrolled IS 'Second Factor Enrolled';
COMMENT ON COLUMN lfdig.online_account.account_status IS 'Account Status';
COMMENT ON COLUMN lfdig.online_account.registered_at IS 'Registered At';
COMMENT ON COLUMN lfdig.online_account.last_login_at IS 'Last Login At';
COMMENT ON COLUMN lfdig.online_account.failed_count IS 'Failed Sign-in Count';
COMMENT ON COLUMN lfdig.online_account.locked_until IS 'Locked Until';
COMMENT ON COLUMN lfdig.online_account.closed_at IS 'Closed At';
COMMENT ON TABLE lfdig.login_event IS 'Login Event: Each sign-in attempt and its result';
COMMENT ON COLUMN lfdig.login_event.event_id IS 'Event Identifier';
COMMENT ON COLUMN lfdig.login_event.occurred_at IS 'Occurred At';
COMMENT ON COLUMN lfdig.login_event.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.login_event.login_result IS 'Login Result';
COMMENT ON COLUMN lfdig.login_event.client_ip IS 'Client Address';
COMMENT ON COLUMN lfdig.login_event.user_agent IS 'User Agent';
COMMENT ON COLUMN lfdig.login_event.device_hash IS 'Device Hash';
COMMENT ON TABLE lfdig.web_session IS 'Web Session: Live sessions of customers and staff; the cookie''s token is never stored, only its hash';
COMMENT ON COLUMN lfdig.web_session.token_hash IS 'Token Hash';
COMMENT ON COLUMN lfdig.web_session.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.web_session.staff_user_id IS 'Staff User Identifier';
COMMENT ON COLUMN lfdig.web_session.created_at IS 'Created At';
COMMENT ON COLUMN lfdig.web_session.expires_at IS 'Expires At';
COMMENT ON COLUMN lfdig.web_session.last_seen_at IS 'Last Seen At';
COMMENT ON COLUMN lfdig.web_session.client_ip IS 'Client Address';
COMMENT ON TABLE lfdig.id_check IS 'Identity Check: Identity checks at registration, application, claim, alteration and password reset';
COMMENT ON COLUMN lfdig.id_check.check_id IS 'Check Identifier';
COMMENT ON COLUMN lfdig.id_check.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.id_check.party_no IS 'Party Number';
COMMENT ON COLUMN lfdig.id_check.purpose IS 'Purpose';
COMMENT ON COLUMN lfdig.id_check.method IS 'Method';
COMMENT ON COLUMN lfdig.id_check.provider_ref IS 'Provider Reference';
COMMENT ON COLUMN lfdig.id_check.result IS 'Result';
COMMENT ON COLUMN lfdig.id_check.score IS 'Match Score';
COMMENT ON COLUMN lfdig.id_check.checked_at IS 'Checked At';
COMMENT ON TABLE lfdig.quote IS 'Quote: Each quote calculated online, saved or applied for; kept for twelve months';
COMMENT ON COLUMN lfdig.quote.quote_id IS 'Quote Identifier';
COMMENT ON COLUMN lfdig.quote.quote_ref IS 'Quote Reference';
COMMENT ON COLUMN lfdig.quote.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.quote.product_code IS 'Product Code';
COMMENT ON COLUMN lfdig.quote.birth_date IS 'Birth Date';
COMMENT ON COLUMN lfdig.quote.smoker IS 'Smoker';
COMMENT ON COLUMN lfdig.quote.joint_life IS 'Joint Life';
COMMENT ON COLUMN lfdig.quote.term_years IS 'Term Years';
COMMENT ON COLUMN lfdig.quote.pay_frequency IS 'Payment Frequency';
COMMENT ON COLUMN lfdig.quote.monthly_premium IS 'Monthly Premium';
COMMENT ON COLUMN lfdig.quote.quote_status IS 'Quote Status';
COMMENT ON COLUMN lfdig.quote.utm_source IS 'Campaign Source';
COMMENT ON COLUMN lfdig.quote.app_no IS 'Application Number';
COMMENT ON COLUMN lfdig.quote.created_at IS 'Created At';
COMMENT ON COLUMN lfdig.quote.expires_at IS 'Expires At';
COMMENT ON TABLE lfdig.quote_benefit IS 'Quote Benefit: Each benefit in a quote, its cover and premium';
COMMENT ON COLUMN lfdig.quote_benefit.quote_id IS 'Quote Identifier';
COMMENT ON COLUMN lfdig.quote_benefit.benefit_code IS 'Benefit Code';
COMMENT ON COLUMN lfdig.quote_benefit.sum_assured IS 'Sum Assured';
COMMENT ON COLUMN lfdig.quote_benefit.monthly_premium IS 'Monthly Premium';
COMMENT ON TABLE lfdig.app_draft IS 'Application Draft: An online application as it is filled in; its answers are wiped when it is submitted or after seven days';
COMMENT ON COLUMN lfdig.app_draft.draft_id IS 'Draft Identifier';
COMMENT ON COLUMN lfdig.app_draft.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.app_draft.quote_id IS 'Quote Identifier';
COMMENT ON COLUMN lfdig.app_draft.product_code IS 'Product Code';
COMMENT ON COLUMN lfdig.app_draft.step IS 'Step';
COMMENT ON COLUMN lfdig.app_draft.answers IS 'Answers';
COMMENT ON COLUMN lfdig.app_draft.started_at IS 'Started At';
COMMENT ON COLUMN lfdig.app_draft.updated_at IS 'Updated At';
COMMENT ON COLUMN lfdig.app_draft.submitted_at IS 'Submitted At';
COMMENT ON COLUMN lfdig.app_draft.expires_at IS 'Expires At';
COMMENT ON COLUMN lfdig.app_draft.app_no IS 'Application Number';
COMMENT ON TABLE lfdig.e_signature IS 'Electronic Signature: Signatures on applications, mandates, alterations, claims and declarations: the document''s hash and the eIDAS level';
COMMENT ON COLUMN lfdig.e_signature.signature_id IS 'Signature Identifier';
COMMENT ON COLUMN lfdig.e_signature.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.e_signature.purpose IS 'Purpose';
COMMENT ON COLUMN lfdig.e_signature.document_ref IS 'Document Reference';
COMMENT ON COLUMN lfdig.e_signature.document_hash IS 'Document Hash';
COMMENT ON COLUMN lfdig.e_signature.signature_level IS 'Signature Level';
COMMENT ON COLUMN lfdig.e_signature.otp_verified IS 'One-time Passcode Verified';
COMMENT ON COLUMN lfdig.e_signature.client_ip IS 'Client Address';
COMMENT ON COLUMN lfdig.e_signature.signed_at IS 'Signed At';
COMMENT ON TABLE lfdig.inquiry IS 'Inquiry: Questions customers sent through the portal, and the answers';
COMMENT ON COLUMN lfdig.inquiry.inquiry_id IS 'Inquiry Identifier';
COMMENT ON COLUMN lfdig.inquiry.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.inquiry.category IS 'Category';
COMMENT ON COLUMN lfdig.inquiry.subject IS 'Subject';
COMMENT ON COLUMN lfdig.inquiry.body IS 'Body';
COMMENT ON COLUMN lfdig.inquiry.status IS 'Status';
COMMENT ON COLUMN lfdig.inquiry.created_at IS 'Created At';
COMMENT ON COLUMN lfdig.inquiry.answered_at IS 'Answered At';
COMMENT ON COLUMN lfdig.inquiry.answered_by IS 'Answered By';
COMMENT ON COLUMN lfdig.inquiry.answer IS 'Answer';
COMMENT ON TABLE lfdig.notification IS 'Notification: What was sent to each customer: payments due and failed, claim updates, documents, alterations, security; kept for 90 days';
COMMENT ON COLUMN lfdig.notification.notification_id IS 'Notification Identifier';
COMMENT ON COLUMN lfdig.notification.account_id IS 'Account Identifier';
COMMENT ON COLUMN lfdig.notification.notif_type IS 'Notification Type';
COMMENT ON COLUMN lfdig.notification.channel IS 'Channel';
COMMENT ON COLUMN lfdig.notification.policy_no IS 'Policy Number';
COMMENT ON COLUMN lfdig.notification.title IS 'Title';
COMMENT ON COLUMN lfdig.notification.sent_at IS 'Sent At';
COMMENT ON COLUMN lfdig.notification.read_at IS 'Read At';
COMMENT ON TABLE lfdig.notice IS 'Notice: Notices on the portal';
COMMENT ON COLUMN lfdig.notice.notice_id IS 'Notice Identifier';
COMMENT ON COLUMN lfdig.notice.title IS 'Title';
COMMENT ON COLUMN lfdig.notice.body IS 'Body';
COMMENT ON COLUMN lfdig.notice.pinned IS 'Pinned';
COMMENT ON COLUMN lfdig.notice.published_at IS 'Published At';
COMMENT ON COLUMN lfdig.notice.retired_at IS 'Retired At';
COMMENT ON TABLE lfdig.faq IS 'Frequently Asked Question: The help centre''s questions and answers';
COMMENT ON COLUMN lfdig.faq.faq_id IS 'Question Identifier';
COMMENT ON COLUMN lfdig.faq.category IS 'Category';
COMMENT ON COLUMN lfdig.faq.question IS 'Question';
COMMENT ON COLUMN lfdig.faq.answer IS 'Answer';
COMMENT ON COLUMN lfdig.faq.sort_order IS 'Sort Order';
COMMENT ON COLUMN lfdig.faq.active IS 'Active';
COMMENT ON TABLE lfdig.product_listing IS 'Product Listing: The products sold online and what the site says of them';
COMMENT ON COLUMN lfdig.product_listing.listing_id IS 'Listing Identifier';
COMMENT ON COLUMN lfdig.product_listing.product_code IS 'Product Code';
COMMENT ON COLUMN lfdig.product_listing.headline IS 'Headline';
COMMENT ON COLUMN lfdig.product_listing.summary IS 'Summary';
COMMENT ON COLUMN lfdig.product_listing.min_age IS 'Minimum Age';
COMMENT ON COLUMN lfdig.product_listing.max_age IS 'Maximum Age';
COMMENT ON COLUMN lfdig.product_listing.from_premium IS 'Premium From';
COMMENT ON COLUMN lfdig.product_listing.sort_order IS 'Sort Order';
COMMENT ON COLUMN lfdig.product_listing.listed_from IS 'Listed From';
COMMENT ON COLUMN lfdig.product_listing.listed_to IS 'Listed To';
COMMENT ON TABLE lfdig.cookie_consent IS 'Cookie Consent: Visitors'' choices on analytics and marketing cookies (ePrivacy Regulations 2011, S.I. No. 336 of 2011)';
COMMENT ON COLUMN lfdig.cookie_consent.consent_id IS 'Consent Identifier';
COMMENT ON COLUMN lfdig.cookie_consent.visitor_hash IS 'Visitor Hash';
COMMENT ON COLUMN lfdig.cookie_consent.analytics IS 'Analytics Cookies';
COMMENT ON COLUMN lfdig.cookie_consent.marketing IS 'Marketing Cookies';
COMMENT ON COLUMN lfdig.cookie_consent.policy_version IS 'Cookie Policy Version';
COMMENT ON COLUMN lfdig.cookie_consent.consented_at IS 'Consented At';
