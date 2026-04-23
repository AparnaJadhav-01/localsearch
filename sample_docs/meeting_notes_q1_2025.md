# Meeting Notes — Q1 2025 Project Review

Date: 15 January 2025
Time: 10:00 AM — 11:30 AM IST
Location: Conference Room B / Teams Call
Attendees: Aparna J, Rahul M, Sneha T, Vikram P, Priya K (Product)


## Agenda

1. Q4 2024 deliverables retrospective
2. Q1 2025 roadmap review
3. Infrastructure migration update (On-prem to OCI)
4. AI feature integration discussion
5. Action items and owners


---

## 1. Q4 2024 Retrospective

### Completed
- Search module v1 deployed to production (Dec 20)
- Oracle DB migration — Phase 1 complete (3 of 5 schemas migrated)
- Performance benchmarking done: p95 latency < 200ms for all APIs
- Security audit completed, 2 critical findings resolved

### Not Completed / Carried Forward
- Dashboard redesign: delayed due to design dependency (moved to Q1)
- Bulk export feature: 60% done, target Jan 31
- Automated test coverage: currently at 67%, target was 80%

### Key Learnings
- OCI provisioning took longer than estimated — add 2-week buffer for infra tasks
- Dependency on third-party API (payment gateway) caused 3 sprint delays
- Daily standups helped catch blockers early — continue this practice


---

## 2. Q1 2025 Roadmap

### Priority 1 — Must Ship
- [ ] Complete Oracle DB migration Phase 2 (schemas: billing, reporting)
  Owner: Vikram P | Deadline: Feb 15
- [ ] Dashboard redesign go-live
  Owner: Sneha T | Deadline: Feb 28
- [ ] Bulk export feature completion
  Owner: Rahul M | Deadline: Jan 31

### Priority 2 — Should Ship
- [ ] AI-powered search suggestions (using OpenAI embeddings or local model)
  Owner: Aparna J | Deadline: Mar 15
- [ ] Email notification system for long-running jobs
  Owner: Rahul M | Deadline: Mar 1
- [ ] Automated test coverage to 80%
  Owner: Full team | Deadline: Mar 31

### Priority 3 — Nice to Have
- [ ] Dark mode for UI
- [ ] Export to PDF feature
- [ ] Multi-language support (Hindi, Telugu)


---

## 3. Infrastructure Migration — OCI Update

Current Status: Phase 1 complete
- 3 compute instances migrated from on-prem to OCI (ap-mumbai-1 region)
- Object storage buckets configured for document archival
- VCN and security lists set up

Phase 2 Plan (Jan — Feb):
- Migrate Oracle Database 19c to OCI Autonomous Database
- Set up OCI Data Safe for compliance monitoring
- Configure OCI Vault for secrets management
- Estimated downtime: 4-hour maintenance window (Saturday midnight)

Risks:
- Data volume for billing schema is 2.3TB — migration window needs to be extended
- Team needs OCI CLI training — schedule workshop in Week 3

Cost Estimate (OCI):
- Compute (4 instances): ~$180/month
- Autonomous DB: ~$400/month
- Object Storage (5TB): ~$75/month
- Total estimated: ~$655/month (vs $1,100/month on-prem)


---

## 4. AI Feature Integration Discussion

Priya K presented product requirement for AI-powered features:

### Proposed Features
1. Smart Search — semantic search using embeddings instead of keyword matching
2. Document Summarization — auto-summarize uploaded PDFs/DOCX files
3. Q&A over Documents — ask questions, get answers from internal knowledge base (RAG)
4. Auto-tagging — classify uploaded files by topic using LLM

### Technical Approach Discussed
- Use OpenAI API or Anthropic Claude API for LLM features
- Store embeddings in pgvector (PostgreSQL extension) or Pinecone
- RAG pipeline: upload → chunk → embed → store → retrieve → generate
- Estimated additional infra cost: $200-400/month depending on usage

### Decision
- Aparna J to build a proof of concept for Smart Search by Feb 28
- Use Claude API (Anthropic) for summarization — better at long documents
- Revisit full AI roadmap in March review meeting

### Concerns Raised
- Data privacy: customer documents should not be sent to external LLM APIs
- Solution: explore on-premise model (Llama 3 via Ollama) for sensitive data
- Vikram to assess data classification policy by Jan 25


---

## 5. Action Items

| # | Action | Owner | Deadline | Status |
|---|--------|-------|----------|--------|
| 1 | Complete bulk export feature | Rahul M | Jan 31 | In Progress |
| 2 | OCI Phase 2 migration plan document | Vikram P | Jan 20 | Not Started |
| 3 | OCI CLI training session for team | Vikram P | Jan 22 | Not Started |
| 4 | AI Smart Search POC | Aparna J | Feb 28 | Not Started |
| 5 | Data classification policy review | Vikram P | Jan 25 | Not Started |
| 6 | Dashboard redesign sign-off from Priya | Sneha T | Jan 17 | Pending |
| 7 | Set up OCI Vault for secrets | Rahul M | Feb 10 | Not Started |
| 8 | Increase test coverage to 80% | All | Mar 31 | In Progress (67%) |


---

## Next Meeting

Date: February 5, 2025
Time: 10:00 AM IST
Agenda: Action item review + OCI Phase 2 go/no-go decision


---

## Notes / Parking Lot

- Rahul asked about moving CI/CD pipeline to OCI DevOps — to be explored in Q2
- Priya mentioned competitor launched similar AI search feature last week — accelerate POC
- Team requested Friday afternoons as no-meeting time — agreed, starting Feb 1
