

# TableQA - 智能表格识别与问答系统

## 项目简介

TableQA 是一个基于深度学习的智能表格识别与问答系统，支持用户上传表格图像，系统自动识别转换为 LaTeX 代码并进行渲染，同时提供基于自然语言的问答功能，帮助用户快速理解和分析表格数据。

## 主要功能

- **表格识别**：将图片中的表格自动转换为 LaTeX 代码
- **代码编辑**：支持手动编辑和优化生成的 LaTeX 代码
- **可视化渲染**：将 LaTeX 代码渲染为美观的表格视图
- **智能问答**：针对表格内容进行自然语言提问与回答
- **多格式导出**：支持将表格导出为 Excel、Markdown 和 HTML 格式

## 系统架构

### 前端架构

- **框架**：Vue.js
- **UI 组件**：Tailwind CSS
- **HTTP 客户端**：Fetch API
- **Markdown 渲染**：marked.js
- **安全处理**：DOMPurify

### 后端架构

- **框架**：FastAPI
- **AI 模型**：通义千问大模型 (Qwen-VL)
- **LaTeX 渲染**：XeTeX
- **认证系统**：基于 JWT 的身份验证
- **流式处理**：Server-Sent Events (SSE)

## 使用指南

### 表格识别流程

1. 点击界面上传按钮，选择包含表格的图片文件
2. 系统自动识别图片中的表格，并生成对应的 LaTeX 代码
3. 用户可以在代码视图查看和编辑 LaTeX 代码
4. 系统会自动渲染 LaTeX 代码，在预览视图中显示表格

### 表格问答功能

1. 在聊天输入框中输入关于表格的问题
2. 系统会实时显示思考过程，并生成相应回答
3. 用户可以继续提问，系统会基于上下文进行回答

### 数据导出功能

点击界面上的导出按钮，可以选择以下格式导出当前表格：

- **Excel**：适合进一步数据分析和处理
- **Markdown**：适合在文档中引用
- **HTML**：适合网页展示

## API 接口文档

### 表格识别接口

```
POST /api/image2latex
```

将图片转换为 LaTeX 代码和渲染后的图片

**请求参数**：

- `file`：表格图片文件（multipart/form-data）

**响应**：

```
{
  "text": "LaTeX代码",
  "image": "渲染后的图片路径"
}
```



### 表格问答接口

```
POST /api/query
```

针对表格内容进行问答

**请求参数**：

```
{
  "latex": "表格的LaTeX代码",
  "query": "用户的问题"
}
```

**响应**：

```
{
  "answer": "问题的回答",
  "think": "思考过程"
}
```

### 流式问答接口

```
POST /api/query-stream
```

以流式方式返回问答结果，实时显示思考过程

**请求参数**：与 `/api/query` 相同

**响应**：Server-Sent Events (SSE) 格式的流式数据

### 表格导出接口

```
POST /api/export
```

将表格导出为不同格式

**请求参数**：

```
{
  "latex": "表格的LaTeX代码",
  "format": "excel|markdown|html"
}
```

**响应**：

```
{
  "content": "导出的内容",
  "filename": "文件名",
  "content_type": "文件类型"
}
```



## 用户认证 API

### 1. 用户注册

创建新用户账户并返回访问令牌

```
POST /api/register
```

#### 请求参数：

**Content-Type**: `application/json`

```
{
  "username": "newuser",
  "email": "user@example.com",
  "password": "secure_password123"
}
```

| 字段名   | 类型   | 必选 | 描述                           |
| -------- | ------ | ---- | ------------------------------ |
| username | string | 是   | 用户名，必须唯一               |
| email    | string | 是   | 邮箱地址，必须是有效格式且唯一 |
| password | string | 是   | 用户密码，将安全哈希存储       |

#### 响应

**Status Code**: 200 OK

```
{
  "access_token": "eyJpZCI6MSwidXNlcm5hbWUiOiJhZG1pbiIsImV4cCI6MTY5NTEyMzQ1Ni4xMjM0NTZ9.8f7d6a912a8d5e10b3d7f7e9a4b6c5d2e1f0",
  "token_type": "bearer",
  "user_info": {
    "id": 1,
    "username": "newuser",
    "email": "user@example.com"
  }
}
```

| 字段名             | 类型    | 描述                      |
| ------------------ | ------- | ------------------------- |
| access_token       | string  | JWT风格的访问令牌         |
| token_type         | string  | 令牌类型，固定为 "bearer" |
| user_info          | object  | 用户基本信息              |
| user_info.id       | integer | 用户唯一ID                |
| user_info.username | string  | 用户名                    |
| user_info.email    | string  | 用户邮箱                  |

#### 错误响应

**Status Code**: 400 Bad Request

```
{
  "detail": "Username or email already exists"
}
```

### 2. 用户登录

使用用户名和密码登录系统并获取访问令牌

```
POST /api/login
```

#### 请求参数

**Content-Type**: `application/json`

```
{
  "username": "admin",
  "password": "admin123"
}
```

| 字段名   | 类型   | 必选 | 描述     |
| -------- | ------ | ---- | -------- |
| username | string | 是   | 用户名   |
| password | string | 是   | 用户密码 |

#### 响应

**Status Code**: 200 OK

```
{
  "access_token": "eyJpZCI6MSwidXNlcm5hbWUiOiJhZG1pbiIsImV4cCI6MTY5NTEyMzQ1Ni4xMjM0NTZ9.8f7d6a912a8d5e10b3d7f7e9a4b6c5d2e1f0",
  "token_type": "bearer",
  "user_info": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com"
  }
}
```

| 字段名       | 类型   | 描述                      |
| ------------ | ------ | ------------------------- |
| access_token | string | JWT风格的访问令牌         |
| token_type   | string | 令牌类型，固定为 "bearer" |
| user_info    | object | 用户基本信息              |

#### 错误响应

**Status Code**: 401 Unauthorized

### 3. 获取用户个人信息

获取当前认证用户的个人信息

```
GET /api/profile
```

#### 请求头

| 请求头名      | 描述                  |
| ------------- | --------------------- |
| Authorization | Bearer {access_token} |

#### 响应

**Status Code**: 200 OK

```
{
  "user_info": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com"
  }
}
```

| 字段名             | 类型    | 描述         |
| ------------------ | ------- | ------------ |
| user_info          | object  | 用户基本信息 |
| user_info.id       | integer | 用户唯一ID   |
| user_info.username | string  | 用户名       |
| user_info.email    | string  | 用户邮箱     |

#### 错误响应

**Status Code**: 401 Unauthorized

```
{
  "detail": "Invalid or expired token"
}
```

或

**Status Code**: 404 Not Found

```
{
  "detail": "User not found"
}
```



### 4. 更新用户个人信息

更新当前认证用户的个人信息，支持修改邮箱和密码

```
PUT /api/profile
```

#### 请求头

| 请求头名      | 描述                  |
| ------------- | --------------------- |
| Authorization | Bearer {access_token} |

#### 请求参数

**Content-Type**: `application/json`

```
{
  "email": "newemail@example.com",
  "password": "new_password123"
}
```



| 字段名   | 类型   | 必选 | 描述         |
| -------- | ------ | ---- | ------------ |
| email    | string | 否   | 新的邮箱地址 |
| password | string | 否   | 新的密码     |

> 注：可以只提供一个字段更新，无需同时更新邮箱和密码

#### 响应

**Status Code**: 200 OK

```
{
  "success": true,
  "message": "Profile updated successfully",
  "user_info": {
    "id": 1,
    "username": "admin",
    "email": "newemail@example.com"
  }
}
```



| 字段名    | 类型    | 描述             |
| --------- | ------- | ---------------- |
| success   | boolean | 操作是否成功     |
| message   | string  | 成功消息         |
| user_info | object  | 更新后的用户信息 |

#### 错误响应

**Status Code**: 400 Bad Request

```
{
  "detail": "Email already in use"
}
```

或

**Status Code**: 401 Unauthorized

```
{
  "detail": "Invalid or expired token"
}
```

或

**Status Code**: 404 Not Found

```
{
  "detail": "User not found"
}
```