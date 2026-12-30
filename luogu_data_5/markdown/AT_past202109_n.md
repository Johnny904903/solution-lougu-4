# AT_past202109_n ジグザグな数列

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_past202109_n

## 题目描述

定义满足以下两个条件之一的序列 $b$ 为“之字形数列”：（记 $|b|$ 为 $b$ 的长度）

- $|b|\ge 2$，且对于所有 $1\le i\lt |b|$，若 $i$ 为奇数则 $b_i\lt b_{i+1}$，否则 $b_i\gt b_{i+1}$。

- $|b|\ge 2$，且对于所有 $1\le i\lt |b|$，若 $i$ 为奇数则 $b_i\gt b_{i+1}$，否则 $b_i\lt b_{i+1}$。

给定一个长为 $n$ 的数列 $a$。众所周知，$a$ 中（不一定连续）的非空子序列的个数为 $2^n-1$。请求出在所有这些子序列中，有多少个“之字形数列”？答案模 $(10^9+7)$。

## 输入格式

共两行，第一行为一个整数 $n$，第二行为 $n$ 个整数，表示数列 $a$。

## 输出格式

一行一个整数表示题目所求。

## 样例

### 样例输入 #1

```text
3
1 3 2
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
3
1 3 3
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
4
2 2 2 2
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
6
83 65 79 54 88 69
```

### 样例输出 #4

```text
44
```

## 提示

#### 样例 #1 解释

所有长大于 $1$ 的子序列均满足条件。

#### 样例 #2 解释

注意，即使两个子序列相同，但由于位置不同，我们还是要把它算两次。

#### 数据规模与约定

$1\le n\le 2\times 10^5$，$1\le a_i\le 10^9$。

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_past202109_n ジグザグな数列

- 作者：pyz51（UID 1188369）
- 发布时间：2026-09-15 20:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bjo8isiw

[AC 记录](https://atcoder.jp/contests/past202109-open/submissions/79265653)

首先可以维护两个数组 $dp1,dp2$。表示下一个数应该更大/小。

转移以 $dp1_i$ 为例，$dp1_i= \sum\limits_{j=1}^{i-1} dp2_j+1[a_j>a_i]$，转移太慢，不可接受。

考虑优化，开两个权值树状数组，分别存 $dp1$ 和 $dp2$。

每次将 $dp1$ 存到 $a_i$ 的位置，查询的时候找位置大于 $a_i$ 的就行，$dp2$ 同理。

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5;
const int M=2e5+5;
const int inf=2147483647;
const long long lof=9223372036854775807;
#define ll long long
#define bug cout<<"...here..."<<endl;
#define mem(a,b) memset(a,b,sizeof a)
#define CLOSE ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define F first
#define S second
#define lowbit(x) (x&-x)
inline ll read(){
    ll x=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9'){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=getchar();
    }
    return x*f;
}
int Stack[105];
inline void print(ll x){
    int cnt=0;
    if(x<0) putchar('-'),x=-x;
    while(x){
        Stack[++cnt]=x%10;
        x/=10;
    }
    while(cnt--) putchar((char)Stack[cnt+1]+'0');
    return;
}
#define int ll
int n,a[N];
int dp[N][2],lsh[N],tot,ans;
const int mod=1e9+7;
struct BIT{
    int tree[N];
    void add(int x,int v){
        for(;x<=tot;x+=lowbit(x)) tree[x]=(tree[x]+v)%mod;
    }
    int query(int x){
        int res=0;
        for(;x;x-=lowbit(x)) res=(res+tree[x])%mod;
        return res;
    }
}bit[2];
signed main(){
    CLOSE
    cin>>n;
    if(n==1){
        cout<<0;
        return 0;
    }
    for(int i=1;i<=n;i++) cin>>a[i],lsh[i]=a[i],dp[i][0]=dp[i][1]=1;
    sort(lsh+1,lsh+n+1);
    tot=unique(lsh+1,lsh+n+1)-lsh-1;
    for(int i=1;i<=n;i++) a[i]=lower_bound(lsh+1,lsh+tot+1,a[i])-lsh;
    ans=2;
    bit[0].add(a[1],1);
    bit[1].add(a[1],1);
    for(int i=2;i<=n;i++){
        int res0=(bit[0].query(tot)-bit[0].query(a[i])+mod)%mod;
        int res1=bit[1].query(a[i]-1);
        dp[i][0]=(dp[i][0]+res1)%mod;
        dp[i][1]=(dp[i][1]+res0)%mod;
        bit[0].add(a[i],dp[i][0]);
        bit[1].add(a[i],dp[i][1]);
        ans=(ans+dp[i][0]+dp[i][1])%mod;
        // cout<<dp[i][0]<<' '<<dp[i][1]<<'\n';
    }
    cout<<((ans-(n<<1))%mod+mod)%mod;
    return 0;
}
```

---

### 题解 2：题解：AT_past202109_n 之字形数列

- 作者：SamHH0912（UID 793807）
- 发布时间：2025-03-10 12:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d12lo6dp

题目传送门：[Luogu](https://www.luogu.com.cn/problem/AT_past202109_n) | [AtCoder](https://atcoder.jp/contests/past202109-open/tasks/past202109_n)

---

### 分析

不难想到这是一道 DP。

令 $f_{i,0/1}$ 为选出的序列以 $a_i$ 结尾时，该位置小于/大于前一位的方案数。

再由 $|b|\ge 2$，不难得到

$$f_{i,0}=\displaystyle\sum_{1\le j\lt i,\ a_j\gt a_i}\big(f_{j,1}+1\big)$$

$$f_{i,1}=\displaystyle\sum_{1\le j\lt i,\ a_j\lt a_i}\big(f_{j,0}+1\big)$$

发现需要条件 $a_j\lt a_i$ 或 $a_j\gt a_i$，所以我们先将 $a$ 数组**离散化**，并定义 $g_{i,val,0/1}$ 如下：

- $i$ 为当前计算到的位置下标。
- $val$ 表示选出的序列的末尾数离散化后的值。
- $0/1$ 表示最后一位小于/大于前一位。
- 这个量是计算到第 $i$ 位时，所有序列末尾值为 $val$ 且小于/大于前一位的序列数之和。

显然：

- 当 $a_i\neq val$ 时，$g_{i,val,*}=g_{i-1,val,*}$。
- 否则，$a_i=val$。我们可以得到：

$$f_{i,0}=\displaystyle\Bigg(\sum_{v\gt val}g_{i-1,v,1}\Bigg)+\sum_{1\le j\lt i}[a_j\gt a_i]$$

$$f_{i,1}=\displaystyle\Bigg(\sum_{v\lt val}g_{i-1,v,0}\Bigg)+\sum_{1\le j\lt i}[a_j\lt a_i]$$

$$g_{i,val,0}=g_{i-1,val,0}+f_{i,0}$$

$$g_{i,val,1}=g_{i-1,val,1}+f_{i,1}$$

开三个树状数组，分别维护式子中的三个 $\sum$（两个括号内的式子分别开两个数组，还有一个计数数组；第一个式子的两项需分别通过前缀和相减得到）。



瓶颈时间复杂度 $\mathcal{O}(n\log n)$，空间复杂度 $\mathcal{O}(n)$。

**记得正确取模。**

---

### 代码


```cpp
#include<bits/stdc++.h>
using namespace std;

#define N 200007
#define mod 1000000007
int m,a[N],lsh[N];
struct BIT{//树状数组
	int v[N];
	inline void Add(int x,int d) {for(;x<=m;x+=(x&-x)) v[x]=(v[x]+d)%mod;}
	inline int Sum(int x){int s=0;for(;x;x-=(x&-x)) s=(s+v[x])%mod;return s;}
}c,h[2];//h[0]统计比前一位小，h[1]统计比前一位大 
inline int Mod(int v){return (v%mod+mod)%mod;}//减法专用取模函数

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	
	int n;
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i],lsh[i]=a[i];
	sort(lsh+1,lsh+n+1);m=unique(lsh+1,lsh+n+1)-lsh-1;//离散化
	int Ans=0;//答案
	for(int i=1;i<=n;i++){
		int pos=lower_bound(lsh+1,lsh+m+1,a[i])-lsh;//离散化后值
		if(pos<m){//比前一个小 
			int now=(Mod(h[1].Sum(m)-h[1].Sum(pos))+(c.Sum(m)-c.Sum(pos)))%mod;//f[i][0]
			Ans=(Ans+now)%mod;h[0].Add(pos,now);
		}
		if(pos>1){//比前一个大 
			int now=(h[0].Sum(pos-1)+c.Sum(pos-1))%mod;//f[i][1]
			Ans=(Ans+now)%mod;h[1].Add(pos,now);
		}
		c.Add(pos,1);//更新数字个数
	}
	cout<<Ans<<'\n';
	
	return 0;
}
```

---

**感谢您的阅读！若有不妥之处，还请批评指正！**

---

### 题解 3：题解：AT_past202109_n ジグザグな数列

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-09-14 19:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h3bxgx3a

很套路的 dp。  
设 $dp_{i,0/1}$ 表示以第 $i$ 个结尾，且是第偶数或奇数个的方案数，然后转移和 lis 很像，于是考虑到按值域扔到树状数组上去维护转移即可。  
注意题目中要求 $|b| \ge 2$，需要减去多余的。

---

