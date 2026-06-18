<template>
  <div class="page-container">
    <div class="page-header">
      <h2>学员管理</h2>
      <el-button type="primary" @click="handleAdd">
        <el-icon><Plus /></el-icon>
        新增学员
      </el-button>
    </div>

    <el-card class="search-card">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="姓名">
          <el-input v-model="searchForm.name" placeholder="请输入姓名" clearable @keyup.enter="handleSearch" />
        </el-form-item>
        <el-form-item label="最小年龄">
          <el-input-number v-model="searchForm.min_age" :min="0" :max="100" />
        </el-form-item>
        <el-form-item label="最大年龄">
          <el-input-number v-model="searchForm.max_age" :min="0" :max="100" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">
            <el-icon><Search /></el-icon>
            搜索
          </el-button>
          <el-button @click="handleReset">
            <el-icon><Refresh /></el-icon>
            重置
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card class="table-card">
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="姓名" width="120" />
        <el-table-column prop="gender" label="性别" width="80" />
        <el-table-column prop="age" label="年龄" width="80" />
        <el-table-column prop="birth_date" label="出生日期" width="120" />
        <el-table-column prop="phone" label="联系电话" width="140" />
        <el-table-column prop="has_allergy" label="过敏史" width="100">
          <template #default="{ row }">
            <el-tag :type="row.has_allergy ? 'danger' : 'success'">
              {{ row.has_allergy ? '有' : '无' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="allergy_items" label="过敏项" show-overflow-tooltip />
        <el-table-column prop="emergency_contact_name" label="紧急联系人" width="120" />
        <el-table-column prop="emergency_contact_phone" label="紧急联系电话" width="140" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="handleView(row)">查看</el-button>
            <el-button type="success" link @click="handleEdit(row)">编辑</el-button>
            <el-button type="danger" link @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-pagination
        class="pagination"
        background
        layout="total, sizes, prev, pager, next, jumper"
        :total="total"
        :page-sizes="[10, 20, 50, 100]"
        :page-size="pageSize"
        :current-page="currentPage"
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
      />
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form :model="formData" :rules="formRules" ref="formRef" label-width="120px">
        <el-form-item label="姓名" prop="name">
          <el-input v-model="formData.name" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="性别" prop="gender">
          <el-select v-model="formData.gender" placeholder="请选择性别">
            <el-option label="男" value="男" />
            <el-option label="女" value="女" />
          </el-select>
        </el-form-item>
        <el-form-item label="出生日期" prop="birth_date">
          <el-date-picker
            v-model="formData.birth_date"
            type="date"
            placeholder="选择出生日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="身份证号" prop="id_card">
          <el-input v-model="formData.id_card" placeholder="请输入身份证号" />
        </el-form-item>
        <el-form-item label="联系电话" prop="phone">
          <el-input v-model="formData.phone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="过敏史" prop="has_allergy">
          <el-switch v-model="formData.has_allergy" active-text="有" inactive-text="无" />
        </el-form-item>
        <el-form-item label="过敏项" prop="allergy_items" v-if="formData.has_allergy">
          <el-input
            v-model="formData.allergy_items"
            type="textarea"
            :rows="3"
            placeholder="请输入具体过敏项，多项用逗号分隔，至少一项"
          />
          <div class="form-tip">有过敏史时必须填写至少一项</div>
        </el-form-item>
        <el-form-item label="紧急联系人" prop="emergency_contact_name">
          <el-input v-model="formData.emergency_contact_name" placeholder="请输入紧急联系人姓名" />
        </el-form-item>
        <el-form-item label="紧急联系电话" prop="emergency_contact_phone">
          <el-input v-model="formData.emergency_contact_phone" placeholder="请输入紧急联系电话" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getStudents, createStudent, updateStudent, deleteStudent } from '../api/students'

const router = useRouter()
const tableData = ref([])
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const dialogVisible = ref(false)
const dialogTitle = ref('')
const formRef = ref(null)
const isEdit = ref(false)
const editId = ref(null)

const searchForm = reactive({
  name: '',
  min_age: null,
  max_age: null
})

const formData = reactive({
  name: '',
  gender: '',
  birth_date: '',
  id_card: '',
  phone: '',
  has_allergy: false,
  allergy_items: '',
  emergency_contact_name: '',
  emergency_contact_phone: ''
})

const formRules = {
  name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  birth_date: [{ required: true, message: '请选择出生日期', trigger: 'change' }]
}

const fetchData = async () => {
  try {
    const params = {
      page: currentPage.value,
      page_size: pageSize.value,
      name: searchForm.name || undefined,
      min_age: searchForm.min_age,
      max_age: searchForm.max_age
    }
    const res = await getStudents(params)
    tableData.value = res.items
    total.value = res.total
  } catch (error) {
    ElMessage.error('获取学员列表失败')
  }
}

const handleSearch = () => {
  currentPage.value = 1
  fetchData()
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.min_age = null
  searchForm.max_age = null
  currentPage.value = 1
  fetchData()
}

const handleSizeChange = (val) => {
  pageSize.value = val
  currentPage.value = 1
  fetchData()
}

const handleCurrentChange = (val) => {
  currentPage.value = val
  fetchData()
}

const handleAdd = () => {
  isEdit.value = false
  dialogTitle.value = '新增学员'
  Object.assign(formData, {
    name: '',
    gender: '',
    birth_date: '',
    id_card: '',
    phone: '',
    has_allergy: false,
    allergy_items: '',
    emergency_contact_name: '',
    emergency_contact_phone: ''
  })
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  editId.value = row.id
  dialogTitle.value = '编辑学员'
  Object.assign(formData, {
    name: row.name,
    gender: row.gender,
    birth_date: row.birth_date,
    id_card: row.id_card,
    phone: row.phone,
    has_allergy: row.has_allergy,
    allergy_items: row.allergy_items,
    emergency_contact_name: row.emergency_contact_name,
    emergency_contact_phone: row.emergency_contact_phone
  })
  dialogVisible.value = true
}

const handleView = (row) => {
  router.push(`/students/${row.id}`)
}

const handleDelete = (row) => {
  ElMessageBox.confirm('确定要删除该学员吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      await deleteStudent(row.id)
      ElMessage.success('删除成功')
      fetchData()
    } catch (error) {
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

const validateAllergyItems = () => {
  if (formData.has_allergy) {
    if (!formData.allergy_items || !formData.allergy_items.trim()) {
      ElMessage.error('有过敏史时必须填写具体过敏项')
      return false
    }
    const items = formData.allergy_items.split(',').map(item => item.trim()).filter(item => item)
    if (items.length < 1) {
      ElMessage.error('过敏史至少需要填写一项')
      return false
    }
  }
  return true
}

const handleSubmit = async () => {
  if (!validateAllergyItems()) return
  
  try {
    await formRef.value.validate()
  } catch (error) {
    return
  }

  try {
    if (isEdit.value) {
      await updateStudent(editId.value, formData)
      ElMessage.success('更新成功')
    } else {
      await createStudent(formData)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    fetchData()
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '操作失败')
  }
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped>
.page-container {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.page-header h2 {
  margin: 0;
  color: #303133;
}

.search-card,
.table-card {
  border-radius: 8px;
}

.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

.form-tip {
  font-size: 12px;
  color: #909399;
  margin-top: 4px;
}
</style>
