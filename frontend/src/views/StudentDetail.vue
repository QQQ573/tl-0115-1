<template>
  <div class="page-container">
    <div class="page-header">
      <el-button @click="goBack">
        <el-icon><ArrowLeft /></el-icon>
        返回
      </el-button>
      <h2>学员详情</h2>
    </div>

    <el-card v-if="student" class="info-card">
      <template #header>
        <div class="card-header">
          <span>基本信息</span>
          <el-button type="primary" @click="handleEdit">
            <el-icon><Edit /></el-icon>
            编辑
          </el-button>
        </div>
      </template>
      <el-descriptions :column="3" border>
        <el-descriptions-item label="姓名">{{ student.name }}</el-descriptions-item>
        <el-descriptions-item label="性别">{{ student.gender || '-' }}</el-descriptions-item>
        <el-descriptions-item label="年龄">{{ age }} 岁</el-descriptions-item>
        <el-descriptions-item label="出生日期">{{ student.birth_date }}</el-descriptions-item>
        <el-descriptions-item label="身份证号">{{ student.id_card || '-' }}</el-descriptions-item>
        <el-descriptions-item label="联系电话">{{ student.phone || '-' }}</el-descriptions-item>
        <el-descriptions-item label="过敏史">
          <el-tag :type="student.has_allergy ? 'danger' : 'success'">
            {{ student.has_allergy ? '有' : '无' }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="过敏项" :span="2">
          {{ student.allergy_items || '-' }}
        </el-descriptions-item>
        <el-descriptions-item label="紧急联系人">{{ student.emergency_contact_name || '-' }}</el-descriptions-item>
        <el-descriptions-item label="紧急联系电话">{{ student.emergency_contact_phone || '-' }}</el-descriptions-item>
      </el-descriptions>
    </el-card>

    <el-card class="history-card">
      <template #header>
        <div class="card-header">
          <span>历史报名记录（续报查询）</span>
          <el-tag type="info">共 {{ enrollments.length }} 条</el-tag>
        </div>
      </template>
      <el-table :data="enrollments" border stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column label="营期名称" min-width="200">
          <template #default="{ row }">
            {{ row.camp?.name || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="营种" width="100">
          <template #default="{ row }">
            <el-tag v-if="row.camp" type="primary">{{ row.camp.camp_type }}</el-tag>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="enrollment_date" label="报名日期" width="120" />
        <el-table-column label="营期时间" width="200">
          <template #default="{ row }">
            <span v-if="row.camp">{{ row.camp.start_date }} 至 {{ row.camp.end_date }}</span>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="payment_status" label="缴费状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getPaymentTagType(row.payment_status)">
              {{ getPaymentText(row.payment_status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="健康告知" width="100">
          <template #default="{ row }">
            <el-link v-if="row.health_declaration_file" type="primary" :href="row.health_declaration_file" target="_blank">
              查看扫描件
            </el-link>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="notes" label="备注" show-overflow-tooltip />
      </el-table>
      <el-empty v-if="!loading && enrollments.length === 0" description="暂无报名记录" />
    </el-card>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getStudent, getStudentEnrollments } from '../api/students'
import { getCamps } from '../api/camps'

const route = useRoute()
const router = useRouter()
const student = ref(null)
const enrollments = ref([])
const loading = ref(false)
const campMap = ref({})

const age = computed(() => {
  if (!student.value?.birth_date) return '-'
  const birth = new Date(student.value.birth_date)
  const today = new Date()
  let age = today.getFullYear() - birth.getFullYear()
  const m = today.getMonth() - birth.getMonth()
  if (m < 0 || (m === 0 && today.getDate() < birth.getDate())) {
    age--
  }
  return age
})

const getPaymentText = (status) => {
  const map = {
    unpaid: '未缴费',
    paid: '已缴费',
    partial: '部分缴费',
    refunded: '已退款'
  }
  return map[status] || status
}

const getPaymentTagType = (status) => {
  const map = {
    unpaid: 'info',
    paid: 'success',
    partial: 'warning',
    refunded: 'danger'
  }
  return map[status] || 'info'
}

const fetchStudent = async () => {
  try {
    const data = await getStudent(route.params.id)
    student.value = data
  } catch (error) {
    ElMessage.error('获取学员信息失败')
  }
}

const fetchEnrollments = async () => {
  loading.value = true
  try {
    const data = await getStudentEnrollments(route.params.id)
    enrollments.value = data
  } catch (error) {
    ElMessage.error('获取报名记录失败')
  } finally {
    loading.value = false
  }
}

const fetchCamps = async () => {
  try {
    const res = await getCamps({ page: 1, page_size: 100 })
    const map = {}
    res.items.forEach(camp => {
      map[camp.id] = camp
    })
    campMap.value = map
    enrollments.value = enrollments.value.map(e => ({
      ...e,
      camp: campMap.value[e.camp_id] || null
    }))
  } catch (error) {
    console.error('获取营期信息失败')
  }
}

const goBack = () => {
  router.push('/students')
}

const handleEdit = () => {
  router.push('/students')
}

onMounted(() => {
  fetchStudent()
  fetchEnrollments().then(() => {
    fetchCamps()
  })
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
  align-items: center;
  gap: 16px;
}

.page-header h2 {
  margin: 0;
  color: #303133;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.info-card,
.history-card {
  border-radius: 8px;
}
</style>
