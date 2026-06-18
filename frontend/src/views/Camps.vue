<template>
  <div class="page-container">
    <div class="page-header">
      <h2>营期管理</h2>
      <el-button type="primary" @click="handleAdd">
        <el-icon><Plus /></el-icon>
        新增营期
      </el-button>
    </div>

    <el-card class="search-card">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="营期名称">
          <el-input v-model="searchForm.name" placeholder="请输入营期名称" clearable @keyup.enter="handleSearch" />
        </el-form-item>
        <el-form-item label="营种">
          <el-select v-model="searchForm.camp_type" placeholder="请选择营种" clearable>
            <el-option label="夏令营" value="夏令营" />
            <el-option label="冬令营" value="冬令营" />
            <el-option label="周末营" value="周末营" />
            <el-option label="特训营" value="特训营" />
          </el-select>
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
        <el-table-column prop="name" label="营期名称" min-width="180" />
        <el-table-column prop="camp_type" label="营种" width="100">
          <template #default="{ row }">
            <el-tag type="primary">{{ row.camp_type }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="start_date" label="开始日期" width="120" />
        <el-table-column prop="end_date" label="结束日期" width="120" />
        <el-table-column label="适龄范围" width="120">
          <template #default="{ row }">
            {{ row.age_min }} - {{ row.age_max }} 岁
          </template>
        </el-table-column>
        <el-table-column prop="capacity" label="招生人数" width="100" />
        <el-table-column prop="description" label="描述" show-overflow-tooltip />
        <el-table-column label="操作" width="160" fixed="right">
          <template #default="{ row }">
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
        <el-form-item label="营期名称" prop="name">
          <el-input v-model="formData.name" placeholder="请输入营期名称" />
        </el-form-item>
        <el-form-item label="营种" prop="camp_type">
          <el-select v-model="formData.camp_type" placeholder="请选择营种" style="width: 100%">
            <el-option label="夏令营" value="夏令营" />
            <el-option label="冬令营" value="冬令营" />
            <el-option label="周末营" value="周末营" />
            <el-option label="特训营" value="特训营" />
          </el-select>
        </el-form-item>
        <el-form-item label="开始日期" prop="start_date">
          <el-date-picker
            v-model="formData.start_date"
            type="date"
            placeholder="选择开始日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="结束日期" prop="end_date">
          <el-date-picker
            v-model="formData.end_date"
            type="date"
            placeholder="选择结束日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="最小年龄" prop="age_min">
          <el-input-number v-model="formData.age_min" :min="0" :max="100" />
        </el-form-item>
        <el-form-item label="最大年龄" prop="age_max">
          <el-input-number v-model="formData.age_max" :min="0" :max="100" />
        </el-form-item>
        <el-form-item label="招生人数" prop="capacity">
          <el-input-number v-model="formData.capacity" :min="1" :max="1000" />
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input
            v-model="formData.description"
            type="textarea"
            :rows="3"
            placeholder="请输入营期描述"
          />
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
import { ElMessage, ElMessageBox } from 'element-plus'
import { getCamps, createCamp, updateCamp, deleteCamp } from '../api/camps'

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
  camp_type: ''
})

const formData = reactive({
  name: '',
  camp_type: '',
  start_date: '',
  end_date: '',
  age_min: 6,
  age_max: 18,
  capacity: 50,
  description: ''
})

const formRules = {
  name: [{ required: true, message: '请输入营期名称', trigger: 'blur' }],
  camp_type: [{ required: true, message: '请选择营种', trigger: 'change' }],
  start_date: [{ required: true, message: '请选择开始日期', trigger: 'change' }],
  end_date: [{ required: true, message: '请选择结束日期', trigger: 'change' }]
}

const fetchData = async () => {
  try {
    const params = {
      page: currentPage.value,
      page_size: pageSize.value,
      name: searchForm.name || undefined,
      camp_type: searchForm.camp_type || undefined
    }
    const res = await getCamps(params)
    tableData.value = res.items
    total.value = res.total
  } catch (error) {
    ElMessage.error('获取营期列表失败')
  }
}

const handleSearch = () => {
  currentPage.value = 1
  fetchData()
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.camp_type = ''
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
  dialogTitle.value = '新增营期'
  Object.assign(formData, {
    name: '',
    camp_type: '',
    start_date: '',
    end_date: '',
    age_min: 6,
    age_max: 18,
    capacity: 50,
    description: ''
  })
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  editId.value = row.id
  dialogTitle.value = '编辑营期'
  Object.assign(formData, {
    name: row.name,
    camp_type: row.camp_type,
    start_date: row.start_date,
    end_date: row.end_date,
    age_min: row.age_min,
    age_max: row.age_max,
    capacity: row.capacity,
    description: row.description
  })
  dialogVisible.value = true
}

const handleDelete = (row) => {
  ElMessageBox.confirm('确定要删除该营期吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      await deleteCamp(row.id)
      ElMessage.success('删除成功')
      fetchData()
    } catch (error) {
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

const handleSubmit = async () => {
  try {
    await formRef.value.validate()
  } catch (error) {
    return
  }

  try {
    if (isEdit.value) {
      await updateCamp(editId.value, formData)
      ElMessage.success('更新成功')
    } else {
      await createCamp(formData)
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
</style>
