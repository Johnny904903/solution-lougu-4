# AT_snuke21_d Subsequence

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_snuke21_d

## 题目描述

[problemUrl]: https://atcoder.jp/contests/snuke21/tasks/snuke21_d

## 输入格式

http://snuke21.contest.atcoder.jp/data/other/snuke21/problem.pdf

## 提示

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_snuke21_d Subsequence

- 作者：HirasawaYuii（UID 403813）
- 发布时间：2025-10-29 19:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9xq97hc7

# AT_snuke21_d Subsequence 题解

模拟赛考了，没想到爆标了，这里给出一个 $O(n)$ 的做法。

题意略。

首先有一个性质：

对于所有由  $c$ 个 $0$，$d$ 个 $1$ 组成的任意串，他对答案的贡献是相等的。

所以我们现在可以把问题转化为所有由  $a$ 个 $0$，$b$ 个 $1$ 组成的任意串，其中有子序列为 $000\dots 0111\dots 11$（$c$ 个 $0$，$d$ 个 $1$）的个数。

通过组合数求解，从枚举子序列最后一个 $0$ 位置的角度出发，当该位置为 $i$ 时，前面的方案数为 $C_{i-1}^{c-1}$，后面的方案数为 $C_{a+b-i}^{b+c-i}$。

最后乘一个 $C_{c+d}^d$ 即可。

若通过阶乘预处理组合数，时间复杂度为 $O(n)$。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
#define eb emplace_back
ll rd(){ll f=1,x=0;char c=getchar();while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}while(c>='0'&&c<='9'){x=x*10+c-'0',c=getchar();}return f*x;}
void writ(ll x){if(x<0){x=-x;putchar('-');}if(x>9)writ(x/10);putchar(x%10+'0');}
void wr(ll x){writ(x);puts("");}
void wr_(ll x){writ(x);putchar(' ');}
const ll N = 1e4+5, M = 1e9+7, inf = 0x3f3f3f3f;

ll a, b, c, d;
int f[N][N];

ll C(int n, int m) {
	if(n < m) return 0;
    if(n == m) return 1;
	return f[n][m];
}
void solve() {
	a = rd(), b = rd(), c = rd(), d = rd();
	f[0][0] = 1;
	for(ll i = 1; i <= a+b; i++) {
		f[i][0] = 1;
		for(ll j = 1; j <= i; j++) {
			f[i][j] = (f[i-1][j-1]+f[i-1][j])%M;
		}
	}
	ll ans = 0;
	for(ll i = c; i <= b-d+c; i++) {
		ans = (ans+C(i-1, c-1)*C(a+b-i, b+c-i)%M)%M;
	}
	ans = ans*C(c+d, d)%M;
	wr(ans);
}

signed main() {
	ll T = 1;
	while(T--) solve();
	return 0;
}
```

---

### 题解 2：题解：AT_snuke21_d Subsequence

- 作者：xuan_gong_dong（UID 247949）
- 发布时间：2024-08-20 08:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6m3l00ps

## 题面

[Subsequence](https://www.luogu.com.cn/problem/AT_snuke21_d)
## 分析

很难不看出这是一道组合数学的题。

考虑在 $S$ 序列中先将其子序列 $T$ 看成一个整体，再计算剩下的 $0$ 和 $1$ 所能组成的序列个数。

再考虑 $T$ 序列，显然 $T$ 有 $C_{c+d+1}^{c}$ 种，隔板法直接得到该式子。

因为 $0\leq a,b,c,d\leq 2*10^3$。组合数可以直接递推得到就行了。

## Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=1e9+7;
int C[4030][4030];//
int ans=0;
int cc(int x,int y)
{
	if(x<1)return 1;
	if(x<y)return 0;
	return C[x][y];
}
void solve(int step,int a,int b,int c,int d,int ii)
{
//	int sum=0;
//	sum=C[c+d+1][c+1];
////	printf("step1=%lld  ",sum);
//	sum=sum*C[a-c+b-d+1][a-c+1];
////	printf("step2=%lld  ",sum);	
//	sum=sum%mod;
//	sum=sum*(a-c+b-d+1)%mod;
////	printf("step3=%lld\n",sum);	
//	sum=sum%mod;
//	ans+=(sum*step)%mod;
//	ans=ans%mod;
//	step=-step;
//	a-=c;
//	b-=d;
//	if(a>=c&&b>=d)
//	{
//		solve(step,a,b,c,d,ii++);
//	}
//	else
//	{
//		int sum2=0;
//		sum2=C[a+c+1][c+1];
//		sum2*=C[a+c+2][1];
//		sum2=sum2%mod;
//		sum2*=C[c+d+1][c+1];
//		sum2=sum2%mod;
//		ans-=sum2;
//		ans=(ans+mod)%mod;
//	}
	for(int i=0;i<=a-c;i++)
	{
		for(int j=0;j<=b-d;j++)
		{
			ans+=(((cc(i+d,d)*cc(j+c,c))%mod)*cc(a+b-c-d-i-j+1,a-c-i+1))%mod;
			ans=ans%mod;
		}
	}
	if(ans==0)ans=1;
	ans=ans*cc(c+d+1,c+1);
	ans=ans%mod;
}
void init()
{
	C[1][1]=1;
	for(int i=2;i<=4020;i++)
	{
		for(int j=1;j<=i;j++)
		{
			C[i][j]=C[i-1][j]+C[i-1][j-1];
			C[i][j]=C[i][j]%mod;
		}
	}
}
signed main()
{
	init();
	int a,b,c,d;	
	scanf("%lld%lld%lld%lld",&a,&b,&c,&d);
	solve(1,a,b,c,d,1);
	printf("%lld",ans);
	return 0;
}
```

---

