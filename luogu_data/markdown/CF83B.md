# CF83B Doctor

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF83B

## 题目描述

队列中有 $n$ 只动物正在排队等着见“杜利特医生”。每当一只动物进入诊室，医生会对它进行检查，开处方，安排检查，甚至可能安排额外的检查。医生非常了解森林里的所有动物，因此她准确知道队列中第 $i$ 只动物一共需要见医生 $a_{i}$ 次。我们假设检查花费的时间远远超过做检查和其他附加流程，因此每当一只动物结束诊疗离开后，会立即回到队尾（当然，如果它已经获得了需要的全部检查次数，它就不用再排队，直接回家）。

医生计划在接待了 $k$ 只动物后下班，因此她需要知道那时队列的情况。由于医生工作时间很长，不能被这些琐事分心，于是请你帮她计算。

## 输入格式

输入的第一行包含两个用空格分隔的整数 $n$ 和 $k$（$1 \leq n \leq 10^{5}$，$0 \leq k \leq 10^{14}$）。第二行包含 $n$ 个整数 $a_{1},a_{2},...,a_{n}$（$1 \leq a_{i} \leq 10^{9}$）。

请不要在 C++ 中使用 %lld 格式符读写 64 位整数。推荐使用 cin、cout 流（也可以使用 %I64d 格式符）。

## 输出格式

如果医生总共完成的检查次数少于 $k$ 次，则输出一个数字“-1”（不含引号）。否则，输出一行按顺序排列的动物编号，表示此时队列的情况。

注意输出的序列可能为空。在这种情况下，你可以什么都不输出，也可以只输出一个回车，两者都会被接受。

## 样例

### 样例输入 #1

```text
3 3
1 2 1
```

### 样例输出 #1

```text
2 
```

### 样例输入 #2

```text
4 10
3 3 2 1
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
7 10
1 3 3 1 2 3 1
```

### 样例输出 #3

```text
6 2 3 
```

## 提示

对于第一个样例：

- 检查前：$ \{1,2,3\} $
- 第一次检查后：$ \{2,3\} $
- 第二次检查后：$ \{3,2\} $
- 第三次检查后：$ \{2\} $

对于第二个样例：

- 检查前：$ \{1,2,3,4,5,6,7\} $
- 第一次检查后：$ \{2,3,4,5,6,7\} $
- 第二次检查后：$ \{3,4,5,6,7,2\} $
- 第三次检查后：$ \{4,5,6,7,2,3\} $
- 第四次检查后：$ \{5,6,7,2,3\} $
- 第五次检查后：$ \{6,7,2,3,5\} $
- 第六次检查后：$ \{7,2,3,5,6\} $
- 第七次检查后：$ \{2,3,5,6\} $
- 第八次检查后：$ \{3,5,6,2\} $
- 第九次检查后：$ \{5,6,2,3\} $
- 第十次检查后：$ \{6,2,3\} $

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：CF83B Doctor题解

- 作者：小杨小小杨（UID 315398）
- 发布时间：2022-08-09 15:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/6c97q3nw

## 题意
翻译非常好懂，非常敬业。
## 思路
~~目前的最优解，欢迎吊打。~~

看到题解是二分的，感觉，是不是有点小题大做了……     
提供一个利用数学中的周期问题的方法。   
假设每一个数都不会被消去，你只需要不停地减，那么相信大家一定都会做，即使那个 $k$ 这么大。     
但一个数是会被消去的。    
我们来考虑一下：如果一个数要被消去，那么它的数值要变成 $0$，所以我们可以算出，假设它的数值为 $x$，一共有 $y$ 个数而且其他数都不比它小，那么它理应会在第 $(x - 1 ) \times y + 1$ 次被消去。   
但是这样有两个限制：

1. 这个数不一定在第一位。
2. 剩下的数不一定都不比它小。

这个时候，我们是否可以把最后的那一下补完一个周期，那么就可以对其进行排序，然后从数值小的开始一个个消去，最后的几个再暴力模拟一下就行了！
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m,i,sum,x,flag;
struct Node{
	long long x,i;
}a[100010];
bool cmp(Node x,Node y){return x.x<y.x;}
bool cmp1(Node x,Node y){return x.i<y.i;}
int main(){
	scanf("%lld%lld",&n,&m);
	for (i=1;i<=n;i++) scanf("%lld",&a[i].x),a[i].i=i;
	sort(a+1,a+n+1,cmp);
	for (i=1;i<=n;i++)
		if (sum+(a[i].x-x)*(n-i+1)<=m) sum=sum+(a[i].x-x)*(n-i+1),x=a[i].x;
		else break;//周期判定消除
	if (i>n&&sum<m){printf("-1\n");return 0;}
	else if (i>n&&sum==m) return 0;
	x=x+(m-sum)/(n-i+1);m=(m-sum)%(n-i+1);
	i=1;sort(a+1,a+n+1,cmp1);
	while (m>0){
		if (a[i].x>x) a[i].x--,m--;
		i=i%n+1;
	}
	int h=i;
	for (i=1;i<=n;i++,h=h%n+1) if (a[h].x>x) printf("%lld ",a[h].i);
	return 0;
}
```
## 后记
理论上还可以优化，欢迎吊打。

---

### 题解 2：CF83B Doctor 题解

- 作者：yuchenren（UID 250291）
- 发布时间：2022-01-08 15:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8iigtojq

### 题面大意

$n$ 只动物去看病，每只动物要看 $a_i$ 次，每只动物看完 $1$ 次病且还需要继续看病就排到队列尾，医生只看 $k$ 次病，问看完 $k$ 次后队列的情况。

### 解题思路

$0 \le k \le 10^{14}$ 显然不能用模拟。

本题可用二分答案来做，医生看 $1 \sim n$ 次为 $1$ 轮，通过二分求出需要多少轮，最后通过剩余的动物数输出队列的情况。

### 代码

详细解析在注释中。

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, a[100001];
long long k, leftover;//记得开 long long

bool check(long long x) {
	long long sum = 0;
	for (int i = 0; i < n; i++) {
		sum += min((long long)a[i], x);//强转
		if (sum > k) {
			return false;
		}
	}
	return true;
}

int main() {
	cin >> n >> k;
	long long sum = 0;
	for (int i = 0; i < n; i++) {
		cin >> a[i];
		sum += a[i];
	}
	if (k > sum) {
		cout << -1 << endl;
		return 0;
	}
	long long l = 0, r = sum;
	while (l <= r) {//二分
		long long mid = (l + r) / 2;
		if (check(mid)) {
			l = mid + 1;
		} else {
			r = mid - 1;
		}
	}
	sum = 0;
	for (int i = 0; i < n; i++) {
		sum += min((long long)a[i], r);//强转
	}
	leftover = k - sum;
	int st = 0;//没排到的开始
	bool flag = true;
	for (int i = 0; i < n; i++) {
		a[i] -= min((long long)a[i], r);//强转
		if (a[i]) {
			if (leftover == 0 && flag == true) {
				flag = false;
				st = i;
			} else if (leftover > 0) {
				leftover--;
				a[i]--;
			}
		}
	}
	for (int i = st; i < n; i++) {//先是上一轮
		if (a[i]) {
			cout << i + 1 << " ";//别忘了+1
		}
	}
	for (int i = 0; i < st; i++) {//再是第二轮开始
		if (a[i]) {
			cout << i + 1 << " ";
		}
	}
	cout << endl;
	return 0;
}
```

---

