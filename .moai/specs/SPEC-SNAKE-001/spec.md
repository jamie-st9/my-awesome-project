---
id: SPEC-SNAKE-001
version: 1.0.0
status: completed
created: 2025-11-15
updated: 2025-11-15
author: @user
priority: HIGH
---

# SPEC-SNAKE-001: Snake Game with Keyboard Controls and Score Tracking

## HISTORY

- **2025-11-15**: 초기 SPEC 생성 - 키보드 조작 및 점수 추적 기능이 있는 Snake game
- **2025-11-15**: 구현 완료 - TDD 방식으로 모든 요구사항 구현 완료, 문서 동기화 완료

---

## 개요

이 명세서는 키보드 조작과 점수 추적 기능을 갖춘 클래식 Snake 게임 구현을 정의합니다. 사용자는 방향키로 뱀을 조작하여 음식을 먹고 점수를 획득하며, 벽이나 자신의 몸에 충돌하면 게임이 종료됩니다.

---

## 요구사항 (EARS 형식)

### Ubiquitous Requirements (항상 참)

**REQ-SNAKE-001** (Ubiquitous):
- **Requirement**: 시스템은 게임 실행 중 항상 게임 화면을 표시해야 함
- **Rationale**: 사용자가 게임 상태를 지속적으로 확인할 수 있어야 함
- **Test**: 게임 실행 중 화면이 항상 표시되는지 확인
- **Priority**: CRITICAL

**REQ-SNAKE-002** (Ubiquitous):
- **Requirement**: 뱀의 위치는 항상 게임 보드 범위 내에 있어야 함
- **Rationale**: 뱀이 화면 밖으로 나가는 것은 게임 오버 조건
- **Test**: 뱀의 모든 세그먼트가 보드 범위 내에 있는지 검증
- **Priority**: CRITICAL

**REQ-SNAKE-003** (Ubiquitous):
- **Requirement**: 점수는 항상 0 이상의 정수 값이어야 함
- **Rationale**: 음수 점수는 의미가 없음
- **Test**: 점수가 항상 0 이상인지 검증
- **Priority**: HIGH

**REQ-SNAKE-004** (Ubiquitous):
- **Requirement**: 게임 보드에는 항상 정확히 하나의 음식이 존재해야 함
- **Rationale**: 게임 진행을 위한 필수 요소
- **Test**: 음식이 항상 하나만 존재하는지 검증
- **Priority**: CRITICAL

---

### Event-Driven Requirements (이벤트 기반)

**REQ-SNAKE-005** (Event-Driven):
- **Requirement**: 사용자가 방향키를 누르면, 시스템은 뱀의 이동 방향을 해당 방향으로 변경해야 함
- **Formal**: G (key_press → F direction_change)
- **Rationale**: 핵심 게임 조작 기능
- **Test**: 방향키 입력 시 뱀의 방향이 변경되는지 확인
- **Timeout**: 즉시 반응 (100ms 이내)
- **Priority**: CRITICAL

**REQ-SNAKE-006** (Event-Driven):
- **Requirement**: 뱀이 음식을 섭취하면, 시스템은 점수를 증가시키고 뱀의 길이를 증가시켜야 함
- **Formal**: G (food_collision → F (score_increase AND length_increase))
- **Rationale**: 게임 진행의 핵심 메커니즘
- **Test**: 음식 섭취 시 점수와 길이가 증가하는지 확인
- **Timeout**: 즉시 반응
- **Priority**: CRITICAL

**REQ-SNAKE-007** (Event-Driven):
- **Requirement**: 뱀이 음식을 섭취하면, 시스템은 새로운 음식을 랜덤한 위치에 생성해야 함
- **Formal**: G (food_collision → F new_food_generation)
- **Rationale**: 게임 지속성을 위한 필수 기능
- **Test**: 음식 섭취 후 새로운 음식이 생성되는지 확인
- **Timeout**: 즉시 반응
- **Priority**: CRITICAL

**REQ-SNAKE-008** (Event-Driven):
- **Requirement**: 뱀이 벽에 충돌하면, 시스템은 게임 오버 상태로 전환해야 함
- **Formal**: G (wall_collision → F game_over)
- **Rationale**: 게임 오버 조건
- **Test**: 벽 충돌 시 게임 오버가 발생하는지 확인
- **Timeout**: 즉시 반응
- **Priority**: CRITICAL

**REQ-SNAKE-009** (Event-Driven):
- **Requirement**: 뱀이 자신의 몸에 충돌하면, 시스템은 게임 오버 상태로 전환해야 함
- **Formal**: G (self_collision → F game_over)
- **Rationale**: 게임 오버 조건
- **Test**: 자기 몸 충돌 시 게임 오버가 발생하는지 확인
- **Timeout**: 즉시 반응
- **Priority**: CRITICAL

**REQ-SNAKE-010** (Event-Driven):
- **Requirement**: 사용자가 재시작 버튼을 누르면, 시스템은 게임을 초기 상태로 재설정해야 함
- **Formal**: G (restart_press → F game_reset)
- **Rationale**: 게임 재시작 기능
- **Test**: 재시작 버튼 클릭 시 게임이 초기화되는지 확인
- **Timeout**: 즉시 반응
- **Priority**: HIGH

---

### State-Driven Requirements (상태 기반)

**REQ-SNAKE-011** (State-Driven):
- **Requirement**: 게임이 실행 중인 상태에서, 뱀은 지속적으로 현재 방향으로 이동해야 함
- **Formal**: G (game_running → G snake_moving)
- **Rationale**: 게임의 핵심 동작
- **Test**: 게임 실행 중 뱀이 지속적으로 이동하는지 확인
- **Priority**: CRITICAL

**REQ-SNAKE-012** (State-Driven):
- **Requirement**: 게임이 일시정지 상태일 때, 모든 게임 동작은 정지되어야 함
- **Formal**: G (game_paused → G all_actions_stopped)
- **Rationale**: 일시정지 기능
- **Test**: 일시정지 상태에서 뱀이 이동하지 않는지 확인
- **Priority**: MEDIUM

**REQ-SNAKE-013** (State-Driven):
- **Requirement**: 게임 오버 상태에서, 뱀의 이동은 정지되고 게임 오버 화면이 표시되어야 함
- **Formal**: G (game_over → G (movement_stopped AND game_over_screen))
- **Rationale**: 게임 오버 처리
- **Test**: 게임 오버 상태에서 적절한 화면이 표시되는지 확인
- **Priority**: CRITICAL

---

### Optional Requirements (선택적)

**REQ-SNAKE-014** (Optional):
- **Requirement**: 사용자가 최고 점수를 달성하면, 시스템은 최고 점수를 저장하고 표시할 수 있음
- **Formal**: G (high_score_achieved → X save_and_display_high_score)
- **Rationale**: 사용자 동기 부여 및 기록 추적
- **Test**: 최고 점수 달성 시 저장 및 표시되는지 확인
- **Priority**: LOW

**REQ-SNAKE-015** (Optional):
- **Requirement**: 점수가 특정 값에 도달하면, 시스템은 게임 속도를 증가시킬 수 있음
- **Formal**: G (score_threshold_reached → X increase_game_speed)
- **Rationale**: 게임 난이도 증가
- **Test**: 점수 임계값 도달 시 속도가 증가하는지 확인
- **Priority**: LOW

**REQ-SNAKE-016** (Optional):
- **Requirement**: 사용자가 일시정지 키를 누르면, 시스템은 게임을 일시정지/재개할 수 있음
- **Formal**: G (pause_key_press → X toggle_pause)
- **Rationale**: 게임 일시정지 기능
- **Test**: 일시정지 키로 게임이 일시정지/재개되는지 확인
- **Priority**: MEDIUM

---

### Unwanted Behaviors (원하지 않는 동작)

**REQ-SNAKE-017** (Unwanted):
- **Requirement**: 뱀이 현재 이동 방향의 반대 방향으로 즉시 이동하려고 하면, 시스템은 이 입력을 무시해야 함
- **Formal**: G (!opposite_direction → !allow_immediate_reverse)
- **Rationale**: 게임 플레이의 공정성 유지
- **Test**: 반대 방향 입력이 무시되는지 확인
- **Priority**: HIGH

**REQ-SNAKE-018** (Unwanted):
- **Requirement**: 뱀이 화면 경계를 벗어나면, 시스템은 게임 오버를 발생시켜야 함
- **Formal**: G (!out_of_bounds → !allow_continuation)
- **Rationale**: 게임 규칙 준수
- **Test**: 화면 밖으로 나가면 게임 오버가 발생하는지 확인
- **Priority**: CRITICAL

**REQ-SNAKE-019** (Unwanted):
- **Requirement**: 음식이 뱀의 몸 위에 생성되면, 시스템은 새로운 위치에 음식을 재생성해야 함
- **Formal**: G (!food_on_snake → !allow_food_placement)
- **Rationale**: 게임 플레이 가능성 보장
- **Test**: 음식이 뱀 위에 생성되지 않는지 확인
- **Priority**: HIGH

**REQ-SNAKE-020** (Unwanted):
- **Requirement**: 게임 실행 중 점수가 음수 값이 되면, 시스템은 이를 0으로 제한해야 함
- **Formal**: G (!negative_score → !allow_negative)
- **Rationale**: 점수 시스템의 무결성
- **Test**: 점수가 음수가 되지 않는지 확인
- **Priority**: MEDIUM

---

## 기술 명세

### 데이터 모델

**Snake 모델**:
```python
{
    "body": "list of (x, y) coordinates",
    "direction": "UP|DOWN|LEFT|RIGHT",
    "length": "integer",
    "speed": "integer (pixels per frame)"
}
```

**Food 모델**:
```python
{
    "position": "(x, y) coordinate",
    "value": "integer (points awarded)"
}
```

**GameState 모델**:
```python
{
    "score": "integer",
    "high_score": "integer",
    "game_over": "boolean",
    "paused": "boolean",
    "level": "integer"
}
```

### 게임 설정

**화면 크기**:
- 기본: 800x600 픽셀
- 게임 보드: 그리드 기반 (예: 40x30 셀, 각 셀 20x20 픽셀)

**게임 속도**:
- 초기 속도: 10 FPS (초당 10프레임)
- 최대 속도: 30 FPS

**색상 스키마**:
- 배경: 검은색 (#000000)
- 뱀: 초록색 (#00FF00)
- 음식: 빨간색 (#FF0000)
- 텍스트: 흰색 (#FFFFFF)

### 키보드 컨트롤

- **↑ (UP)**: 뱀을 위로 이동
- **↓ (DOWN)**: 뱀을 아래로 이동
- **← (LEFT)**: 뱀을 왼쪽으로 이동
- **→ (RIGHT)**: 뱀을 오른쪽으로 이동
- **SPACE** (선택적): 게임 일시정지/재개
- **R** (선택적): 게임 재시작

### 성능 요구사항

- 게임 루프는 최소 30 FPS를 유지해야 함
- 입력 응답 시간은 100ms 이내여야 함
- 화면 업데이트는 매 프레임마다 수행되어야 함

---

## 의존성

- **게임 라이브러리**: Pygame >= 2.6.0
- **Python 버전**: Python >= 3.13 (이미 설정됨)
- **추가 라이브러리**: 없음 (Pygame만으로 충분)

---

## 수락 기준

자세한 테스트 시나리오는 `acceptance.md`를 참조하세요.

---

## 참고사항

- 이 SPEC은 클래식 Snake 게임의 기본 기능에 초점을 맞춤
- 고급 기능(다중 레벨, 파워업, 네트워크 멀티플레이어)은 향후 확장 가능
- 게임 속도는 점수에 따라 자동으로 증가할 수 있음 (선택적)
- 최고 점수는 로컬 파일에 저장 가능 (선택적)


