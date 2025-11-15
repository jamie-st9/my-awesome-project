# 🎯 Cursor에서 MoAI-ADK 사용하기

## ✅ 설치 완료!

현재 상태:
- ✅ Python 3.13.7 설치됨
- ✅ uv 0.9.9 설치됨
- ✅ MoAI-ADK 0.25.5 설치됨
- ✅ `.cursorrules` 생성됨
- ✅ 모든 의존성 설치됨 (36 packages)

## 🚀 Cursor에서 사용 시작하기

### 1단계: Cursor에서 프로젝트 열기

```bash
# PowerShell에서 실행
cd C:\Users\jamie\dev\my-awesome-project\my-project
cursor .
```

또는 Cursor GUI에서:
- File → Open Folder
- `C:\Users\jamie\dev\my-awesome-project\my-project` 선택

### 2단계: Cursor Composer 열기

- **단축키**: `Cmd/Ctrl + I`
- 또는 오른쪽 패널의 Composer 아이콘 클릭

### 3단계: MoAI-ADK 명령어 사용

Composer에 다음과 같이 입력하세요:

#### 예시 1: 프로젝트 초기화
```
Initialize this project with MoAI-ADK.
Auto-detect the project type and create optimal configuration.
```

#### 예시 2: SPEC 생성
```
Create a SPEC document for user authentication feature.
Requirements:
- Email/password login
- Session management with JWT
- Password reset functionality
Use EARS format.
```

#### 예시 3: TDD 구현
```
Implement SPEC-001 using TDD cycle:
1. RED phase: Write failing tests
2. GREEN phase: Minimal implementation
3. REFACTOR phase: Improve code quality
Ensure TRUST 5 validation passes.
```

#### 예시 4: 문서 자동 생성
```
Generate documentation for the implemented authentication feature.
Include:
- API reference
- Architecture diagrams
- Code examples
- Usage guide
```

## 🎯 MoAI-ADK CLI 직접 사용

Cursor의 터미널에서 직접 실행도 가능합니다:

```bash
# 가상환경 활성화 (Windows)
.venv\Scripts\activate

# 또는 uv로 직접 실행
uv run moai-adk --help

# 프로젝트 초기화
uv run moai-adk init

# SPEC 생성
uv run moai-adk plan "user authentication"

# TDD 구현
uv run moai-adk run SPEC-001

# 문서 동기화
uv run moai-adk sync auto SPEC-001
```

## 📚 .cursorrules 활용

`.cursorrules` 파일이 이미 생성되어 있으므로, Cursor는 자동으로:

1. **SPEC-First 방법론** 적용
2. **TDD 사이클** (RED-GREEN-REFACTOR) 강제
3. **TRUST 5 품질 원칙** 검증
4. **19개 전문 에이전트** 활용
5. **125+ 엔터프라이즈 스킬** 활용

## 🎭 페르소나 모드 전환

Cursor Composer에서 다음과 같이 요청:

```
# 심화 학습 모드
"Switch to Yoda mode. Teach me the SPEC-First philosophy in depth."

# 긴급 지원 모드
"R2-D2, quick help! Production login is failing."

# 페어 프로그래밍 모드
"R2-D2 Partner, let's refactor the authentication module together."

# 개인 튜터 모드
"Keating, help me master TDD from fundamentals to expert level."
```

## 🔧 프로젝트 구조

MoAI-ADK가 자동 생성하는 구조:

```
my-project/
├── .moai/                       # MoAI 설정 디렉토리
│   ├── config/
│   │   └── config.json          # 프로젝트 설정
│   ├── specs/
│   │   ├── SPEC-001.md          # 사용자 인증 SPEC
│   │   └── SPEC-002.md          # 결제 처리 SPEC
│   ├── sessions/                # 에이전트 세션 기록
│   └── learning/                # 생성된 학습 자료
├── src/                         # 소스 코드
├── tests/                       # 테스트 코드
├── docs/                        # 자동 생성 문서
├── .cursorrules                 # ✅ Cursor AI 설정
├── .venv/                       # ✅ Python 가상환경
├── pyproject.toml               # ✅ Python 프로젝트 설정
└── README.md                    # 프로젝트 문서
```

## 💡 실전 워크플로우 예시

### 시나리오: "사용자 로그인 기능 구현"

**1단계: SPEC 생성** (Cursor Composer에서)
```
Create a SPEC for user login feature with:
- Email/password authentication
- JWT session management
- Rate limiting (3 failed attempts)
- "Remember me" option
Use EARS format with clear test scenarios.
```

**2단계: TDD 구현** (Cursor Composer에서)
```
Implement SPEC-001 using TDD:
1. Write failing tests for all scenarios
2. Implement minimal code to pass
3. Refactor for quality
4. Validate TRUST 5 principles

Show me each phase clearly.
```

**3단계: 문서 생성** (Cursor Composer에서)
```
Generate complete documentation for SPEC-001:
- API endpoints documentation
- Authentication flow diagram
- Usage examples
- Security considerations
```

**결과**:
- ✅ 명확한 요구사항 (SPEC)
- ✅ 92%+ 테스트 커버리지
- ✅ 프로덕션 준비 코드
- ✅ 자동 동기화된 문서
- ✅ 완전한 추적 가능성

## 🛡️ TRUST 5 자동 검증

모든 구현은 자동으로 검증됩니다:

```
✅ Test-first: 85%+ 테스트 커버리지
✅ Readable: ruff, mypy 검증 통과
✅ Unified: 일관된 코딩 패턴
✅ Secured: OWASP Top 10 검사
✅ Trackable: SPEC → 코드 → 테스트 → 문서 연결
```

## 🎯 Best Practices

### DO ✅
- 항상 SPEC부터 시작
- TDD 사이클 엄격히 준수
- 전문 에이전트 활용 (backend-expert, frontend-expert 등)
- 불명확하면 질문하기
- TRUST 5 검증 통과 확인

### DON'T ❌
- SPEC 없이 코딩 시작
- 테스트 건너뛰기
- 수동으로 문서 작성
- 요구사항 추측하기
- TRUST 5 검증 무시

## 🔍 트러블슈팅

### 문제 1: uv 명령어 실행 안 됨
```bash
# 해결: PowerShell에서 실행 정책 확인
Get-ExecutionPolicy

# Restricted면 변경
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 문제 2: 가상환경 활성화 안 됨
```bash
# 해결: uv로 직접 실행
uv run moai-adk --help

# 또는 가상환경 직접 활성화
.\.venv\Scripts\Activate.ps1
```

### 문제 3: Cursor가 .cursorrules 인식 안 함
```bash
# 해결: Cursor 재시작
# File → Reload Window
```

## 📖 추가 리소스

- **공식 문서**: [README.md](./README.md)
- **한국어 문서**: [README.ko.md](./README.ko.md)
- **GitHub**: https://github.com/modu-ai/moai-adk
- **PyPI**: https://pypi.org/project/moai-adk/

## 🎉 준비 완료!

이제 Cursor를 열고 첫 SPEC을 생성해보세요:

```bash
cursor .
```

Composer (Cmd/Ctrl + I)에서:
```
"Create my first SPEC for a simple user authentication feature"
```

**Happy Coding with MoAI-ADK! 🚀**
