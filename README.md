# 学员档案管理系统

招生办学员档案与营期报名管理系统，基于 Vue 3 + FastAPI + SQLite 技术栈。

## 功能特性

- **学员档案管理**：CRUD 操作，过敏史必填验证，软删除
- **营期管理**：营期 CRUD，支持按营种筛选
- **报名记录**：报名 CRUD，缴费状态管理，健康告知扫描件上传
- **历史续报查询**：学员详情页展示历史报名记录
- **分页检索**：支持按营期、年龄段、姓名等多条件分页查询
- **附件存储**：健康告知扫描件本地存储（uploads 卷）
- **OpenAPI 文档**：自动生成 API 文档
- **Docker 一键启动**：docker-compose 一键部署

## 技术栈

- **前端**：Vue 3 + Vite + Element Plus + Vue Router + Axios
- **后端**：FastAPI + SQLAlchemy + Pydantic
- **数据库**：SQLite
- **部署**：Docker + Nginx

## 快速启动

### 方式一：Docker Compose 一键启动（推荐）

```bash
docker-compose up -d
```

启动后访问：
- 前端：http://localhost:8080
- 后端 API：http://localhost:8000
- API 文档：http://localhost:8000/docs

### 方式二：本地开发

#### 后端启动

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### 前端启动

```bash
cd frontend
npm install
npm run dev
```

前端访问：http://localhost:5173

## ER 图

```
┌──────────────┐       ┌──────────────┐       ┌──────────────┐
│   students    │       │  enrollments  │       │    camps     │
├──────────────┤       ├──────────────┤       ├──────────────┤
│ id (PK)      │◄──────│ id (PK)      │──────►│ id (PK)      │
│ name         │  1   │ student_id(FK)│  *   1 │ name         │
│ gender       │       │ camp_id (FK) │       │ camp_type    │
│ birth_date   │       │ enrollment_date│     │ start_date   │
│ id_card      │       │ payment_status│     │ end_date     │
│ phone        │       │ health_declaration│  │ age_min      │
│ has_allergy  │       │ health_declaration_file│ age_max    │
│ allergy_items│       │ notes        │       │ capacity     │
│ emergency_contact_name│ created_at   │       │ description  │
│ emergency_contact_phone│ updated_at  │       │ created_at   │
│ created_at   │       │ deleted_at   │       │ updated_at   │
│ updated_at   │       └──────────────┘       │ deleted_at   │
│ deleted_at   │                              └──────────────┘
└──────────────┘
        │
        │ 1
        │
        │ *
┌──────────────┐
│  enrollments  │
│  (历史续报)    │
└──────────────┘
```

**关系说明**：
- 一个学员（Student）可以有多条报名记录（Enrollment）→ 一对多
- 一个营期（Camp）可以有多条报名记录（Enrollment）→ 一对多
- 通过学员 ID 可查询其所有历史报名记录（续报查询）
- 所有表均支持软删除（deleted_at 字段）

## 接口清单

### 学员管理 API

| 方法 | 路径 | 描述 |
|------|------|------|
| GET | `/api/students/` | 分页获取学员列表，支持姓名、年龄段筛选 |
| GET | `/api/students/{id}` | 获取单个学员详情 |
| POST | `/api/students/` | 创建学员 |
| PUT | `/api/students/{id}` | 更新学员信息 |
| DELETE | `/api/students/{id}` | 软删除学员 |
| GET | `/api/students/{id}/enrollments` | 获取学员的所有报名记录（历史续报） |

**请求参数（GET /api/students/）**：
- `page`: 页码，默认 1
- `page_size`: 每页条数，默认 10
- `name`: 姓名模糊搜索
- `min_age`: 最小年龄
- `max_age`: 最大年龄

**过敏史验证规则**：
- `has_allergy` 为 `true` 时，`allergy_items` 必填且至少包含一项
- 多项过敏项用英文逗号分隔

### 营期管理 API

| 方法 | 路径 | 描述 |
|------|------|------|
| GET | `/api/camps/` | 分页获取营期列表，支持营种、名称筛选 |
| GET | `/api/camps/{id}` | 获取单个营期详情 |
| POST | `/api/camps/` | 创建营期 |
| PUT | `/api/camps/{id}` | 更新营期信息 |
| DELETE | `/api/camps/{id}` | 软删除营期 |

**请求参数（GET /api/camps/）**：
- `page`: 页码，默认 1
- `page_size`: 每页条数，默认 10
- `camp_type`: 营种筛选（夏令营、冬令营、周末营、特训营）
- `name`: 营期名称模糊搜索

### 报名记录 API

| 方法 | 路径 | 描述 |
|------|------|------|
| GET | `/api/enrollments/` | 分页获取报名记录，支持营期、缴费状态筛选 |
| GET | `/api/enrollments/{id}` | 获取单条报名记录详情 |
| POST | `/api/enrollments/` | 创建报名记录 |
| PUT | `/api/enrollments/{id}` | 更新报名记录 |
| DELETE | `/api/enrollments/{id}` | 软删除报名记录 |
| POST | `/api/enrollments/{id}/upload-health-declaration` | 上传健康告知扫描件 |

**请求参数（GET /api/enrollments/）**：
- `page`: 页码，默认 1
- `page_size`: 每页条数，默认 10
- `camp_id`: 营期 ID 筛选
- `student_id`: 学员 ID 筛选
- `payment_status`: 缴费状态筛选

**缴费状态枚举**：
- `unpaid`: 未缴费
- `paid`: 已缴费
- `partial`: 部分缴费
- `refunded`: 已退款

### 文件访问

- 上传的健康告知扫描件访问路径：`/uploads/{filename}`
- 文件存储在后端 `uploads/` 目录下（Docker 卷挂载）

## 项目结构

```
tl-0115-1/
├── backend/                 # 后端 FastAPI 项目
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py         # 主应用入口
│   │   ├── database.py     # 数据库配置
│   │   ├── models.py       # SQLAlchemy 模型
│   │   ├── schemas.py      # Pydantic 数据模型
│   │   ├── crud.py         # CRUD 操作
│   │   └── routers/        # API 路由
│   │       ├── __init__.py
│   │       ├── students.py
│   │       ├── camps.py
│   │       └── enrollments.py
│   ├── uploads/            # 上传文件目录
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/               # 前端 Vue 3 项目
│   ├── src/
│   │   ├── main.js
│   │   ├── App.vue
│   │   ├── router/
│   │   │   └── index.js
│   │   ├── api/            # API 接口封装
│   │   │   ├── request.js
│   │   │   ├── students.js
│   │   │   ├── camps.js
│   │   │   └── enrollments.js
│   │   └── views/          # 页面组件
│   │       ├── Students.vue
│   │       ├── StudentDetail.vue
│   │       ├── Camps.vue
│   │       └── Enrollments.vue
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   ├── nginx.conf
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## 软删除机制

所有数据表均包含 `deleted_at` 字段：
- 删除操作仅设置 `deleted_at = 当前时间`，不物理删除数据
- 查询时自动过滤已软删除的记录
- 可通过恢复 `deleted_at = NULL` 实现数据恢复

## OpenAPI 文档

启动后端后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 开发说明

### 过敏史验证

后端使用 Pydantic validator 实现过敏史的业务规则验证：
- 当 `has_allergy = true` 时，`allergy_items` 必须非空
- 过敏项数量至少为 1

前端同样实现了表单验证，确保前后端验证逻辑一致。

### 附件上传

- 健康告知扫描件支持 PDF、JPG、PNG 格式
- 文件名使用 UUID 生成，避免重名冲突
- 文件路径存储在 `health_declaration_file` 字段中
