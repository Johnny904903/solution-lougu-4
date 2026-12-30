# AT_dwacon5th_prelims_b Sum AND Subarrays

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2525 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_dwacon5th_prelims_b

## 题目描述

有一天，dwango 公司的员工 Niwango 君发现了一个长度为 $N$ 的整数序列 $(a_1,\ ...,\ a_N)$。Niwango 君对数列 $a$ 的性质产生了兴趣。

数列 $a$ 的任意非空连续子序列 $a_l,\ ...,\ a_r$（$1 \leq l \leq r \leq N$）的**美丽值**定义为 $a_l + ... + a_r$。Niwango 君想知道，在所有可能的 $N(N+1)/2$ 个非空连续子序列中，任选 $K$ 个，计算它们美丽值的按位与（AND）时，能得到的最大值是多少（选取的子序列之间可以有重叠元素）。

请你帮他求出这个最大值。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $K$ $a_1$ $a_2$ $...$ $a_N$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
4 2
2 5 2 5
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
8 4
9 1 8 2 7 5 6 4
```

### 样例输出 #2

```text
32
```

## 提示

## 限制条件

- $2 \leq N \leq 1000$
- $1 \leq a_i \leq 10^9$
- $1 \leq K \leq N(N+1)/2$
- 输入的所有数均为整数

## 样例说明 1

不同的非空连续子序列共有 $10$ 个。全部列举如下：

- 从第 1 个元素开始的：$\{2\},\ \{2, 5\},\ \{2, 5, 2\},\ \{2, 5, 2, 5\}$
- 从第 2 个元素开始的：$\{5\},\ \{5, 2\},\ \{5, 2, 5\}$
- 从第 3 个元素开始的：$\{2\},\ \{2, 5\}$
- 从第 4 个元素开始的：$\{5\}$

（注意：即使数列元素相同，只要起始下标不同，也视为不同的子序列。）

在这些子序列中，任选不同的 $2$ 个子序列，其美丽值的按位与（AND）能得到的最大值是 $12$。这是选择 $\{5, 2, 5\}$（美丽值 $12$）和 $\{2, 5, 2, 5\}$（美丽值 $14$）时可以达到的。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解 AT4495 【Sum AND Subarrays】

- 作者：Licykoc（UID 175456）
- 发布时间：2021-02-08 21:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ot0h2kn5

# 题意：

给定一个长度为 $n$ 的序列，求其各个非空连续子序列和中 $k$ 个的与(&)和最大为多少。

$2 \le n \le 1000$ 。

# $\mathcal{Sol:}$

首先求连续子序列和的话没得优化，只能 $\mathcal{O}(n^2)$ 暴力预处理，接下来考虑取 $k$ 个怎么取。

首先因为答案是与和，所以我们一定要选最高位尽量大的数来组合。这很好证明，因为 $2^x$ 一定大于等于 $2^{x-1}+2^{x-2}+ ... +2^0$ 。基于这点结论，我们就可以贪心的来选数，从大到小枚举答案的每一位，然后挨个判断预处理好的数，如果满足条件的数 $\ge\ k$ 那么代表这一位是可取的，计入总和即可。注意要开`long long `，~~否则会和我一样调1天~~。

综上，我们得到了约为一个 $\mathcal{O}(n^2 \times 63)$ 的算法。

# $Code:$

```cpp
#include <bits/stdc++.h>
#define int long long
#define IOS ios::sync_with_stdio(false),cin.tie(0),cout.tie(0)
using namespace std;
const int MAXN=1e3+10;
typedef long long ll;
int N=0,n,k,ans;
int a[MAXN];
int s[MAXN];
int st[MAXN*MAXN];
signed main () {
	IOS;
	cin>>n>>k;
	for (int i=1;i<=n;++i) cin>>a[i];
	for (int i=1;i<=n;++i) s[i]=s[i-1]+a[i];
   //必要的前缀和预处理，降一位时间复杂度
	for (int len=1;len<=n;++len) 
		for (int i=1;i<=n-len+1;++i) st[++N]=s[i+len-1]-s[i-1];
	for (int bit=62;bit>=0;--bit) {
    //枚举位
		int cnt=0,now=ans+(1ll<<bit);
		for (int i=1;i<=N;++i) if ((now&st[i])==now) ++cnt;
        //如果 & 后还等于自身，那么就说明该数不会使答案变劣，属于满足的情况
		if (cnt>=k) ans=now;
	}
	cout<<ans<<endl;
}
```

---

### 题解 2：题解：AT_dwacon5th_prelims_b Sum AND Subarrays

- 作者：#SUSPENDED#（UID 910642）
- 发布时间：2024-06-09 22:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5ru70dmk

## 前言：
竟然有如此水的绿题。

## 思路：

这题我们可以用贪心思想来完成。

首先将每个数都要求出来，从高位枚举，记录每个数二进制位 $1$ 的个数，若 $1$ 的个数大于等于 $k$ 的时候，则将当前位为 $0$ 的全部删除，同时给 $ans$ 加上当前位的值。

最后再输出 $ans$ 值即可。

## AC Code：

```cpp
#include <bits/stdc++.h>
using namespace std;
const long long N=100007;
long long n,k;
long long a[N];

int main()
{
	//	freopen(".in","r",stdin);
	//	freopen(".out","w",stdout);
	std::ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin >> n >> k;
	for(int i=1;i<=n;i++)
	{
		cin >> a[i];
	}
	vector<long long> v;
	for(long long i=1;i<=n;i++)
	{
		long long sum=0;
		for(long long j=i;j<=n;j++)
		{
			sum+=a[j];
			v.push_back(sum);
		}
	}
	long long ans=0;
	for(long long i=41;i>=0;i--)
	{
		vector<long long> t;
		long long p=((long long)1 << i);
		for(auto e:v)
		{
			if(e&p)
			{
				t.push_back(e);
			}
		}
		if(t.size() >= k)
		{
			ans+=p;
			v.clear();
			v=t;
		}
	}
	cout << ans << endl;
	return 0; 
}
``````

---

### 题解 3：AT_dwacon5th_prelims_b Sum AND Subarrays 题解

- 作者：wht_1218（UID 1065052）
- 发布时间：2024-02-22 11:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9y2zn63p

本题可以简化为求 $n$ 个数最大的按位与的和。

我们可以使用贪心算法解决这个问题。

首先将每个数求出来，从**高位**枚举，记录每个数二进制位 $1$ 的个数，若 $1$ 的个数**大于等于** $k$，则将当前位为 $0$ 的全部删掉，同时 $ans$ 加上当前位的值。

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=1007;
ll a[N];
int main(){
	int n,k;
	cin>>n>>k;
	for(int i=1;i<=n;++i){
		cin>>a[i];
	}vector<ll> v;
	for(int i=1;i<=n;++i){
		ll cnt=0;
		for(int j=i;j<=n;++j){
			cnt+=a[j];
			v.push_back(cnt);
		}
	}ll ans=0;
	for(int i=41;i>=0;--i){//2^0也是数，别忘了！
		vector<ll> t;
		ll p=((ll)1<<i);
		for(auto e:v){
			if(e&p){
				t.push_back(e);
			}
		}if(t.size()>=k){
			ans+=p;
			v.clear();
			v=t;
		}
	}cout<<ans<<endl;//岛国题要换行！
	return 0; 
}
```

---

### 题解 4：解题报告

- 作者：原子げんし（UID 348511）
- 发布时间：2021-04-29 12:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xav8dpkb

em... 这道题真的是恶心

我们可以采取一种构造答案的方法:**猜某一位是否为1**,可以看出,按位与后的值只会缩小.可以贪心:用 $2^x and   $ $sum_i$ 
 ($sum_i$为某一段子序列的和.)
当上式的值不为0时,说明$sum_i$的位数小于等于$2^x$的位数,故答案不变,为最优解.

上代码(递归):
```
#include<bits/stdc++.h>
using namespace std;
long long a[1010];vector<long long>sum;
int N,K;
long long dfs(vector <long long> sum,long long dep=40) {
	if(dep==-1) return 0;//边界
	vector <long long> v; //候选的和
	for(int i=0;i<sum.size();i++) if(sum[i]&(1ll<<dep)) v.push_back(sum[i]);//满足条件时就把候选的和压进去
	if(v.size()>=K) return (1ll<<dep)+dfs(v,dep-1);//有大于等于K个可以的和
	return dfs(sum,dep-1);//不然继续枚举位数
}
int main() {
	int ans=0; cin>>N>>K;
	for(int i=0;i<N;i++) {
		cin>>a[i];
	}
	for(int i=0;i<N;i++) {
		long long cnt=0;
		for(int j=i;j<N;j++) cnt+=a[j], sum.push_back(cnt);//求和
	}
	cout<<dfs(sum)<<endl;
}

```

---

