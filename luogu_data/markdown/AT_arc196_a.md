# AT_arc196_a [ARC196A] Adjacent Delete

- 难度：提高+/省选−（difficulty=4）
- 标签：模拟, 贪心, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc196_a

## 题目描述

给你一个长度为 $N$ 的数列 $A=(A_1,A_2,\cdots,A_N)$。

你需要重复删除数列中的相邻两个元素直到数列长度 $<2$，每次删除的得分是删除的两个元素的差的绝对值。

你的最终得分是所有操作的得分之和。请你找出可能的最大得分。

## 输入格式

第一行一个整数 $N(2\le N\le 3\times 10^5)$。\
第二行 $N$ 个整数 $A_1,A_2,\cdots,A_N(1\le A_i\le 10^9)$。

## 输出格式

输出一行一个数字，表示最大得分。

## 样例

### 样例输入 #1

```text
4
1 2 5 3
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
7
3 1 4 1 5 9 2
```

### 样例输出 #2

```text
14
```

### 样例输入 #3

```text
5
1 1 1 1 1
```

### 样例输出 #3

```text
0
```

## 提示

**样例 1 解释**

在第一次操作中删除 $A_2$ 和 $A_3$，得分是 $\vert A_2-A_3\vert=3$。

第二次操作删除 $A_1$ 和 $A_4$，得分是 $\vert A_1-A_4\vert =2$。

总得分是 $5$。可以证明你不能获得更高的分数，所以答案为 $5$。

By chenxi2009

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：小 Ad-hoc

- 作者：EricWan（UID 377873）
- 发布时间：2025-04-07 13:41
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/zcypnh1b

对于 $n$ 是偶数和奇数分开考虑。

## $n$ 是偶数

我们的理论最大答案是前 $\frac n2$ 大的数的和减后 $\frac n2$ 大的和。

下证一定可以取到。

想象将这前 $\frac n2$ 个数染蓝，将这后 $\frac n2$ 个数染红，你期望蓝色数都产生正贡献，红色数都产生负贡献。

任何一个中间时刻，序列中一定存在蓝色和红色的数，所以就必定有一对相邻的不同色的数，我们就操作这一对数，因为蓝色的总不小于红色的，所以当前操作合法。问题规模减小，继续做即可。

## $n$ 是奇数

肯定恰好有一个元素没有被取到，我们可以证明这个元素下标一定是奇数。（显然，反证，如果它的某一侧元素数量是奇数，那一侧一定删不完）

然后我们就可以枚举这个活下来的数的位置，左右都使用 $n$ 是偶数的方法处理即可。

维护方法是对顶堆，不会的可以学。

代码不短

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n, a[1000005], ans, l[1000005], r[1000005];
set<pair<int, pair<int, int> > > st;
priority_queue<int> q1;
priority_queue<int, vector<int>, greater<int> > q2;
int s1, s2, ans1[1000005], ans2[1000005];
signed main() {
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
	}
	if (1 & ~n) {
		sort(a + 1, a + n + 1);
		for (int i = 1; i <= n / 2; i++) {
			ans -= a[i];
		}
		for (int i = n / 2 + 1; i <= n; i++) {
			ans += a[i];
		}
		cout << ans << endl;
		return 0;
	}
	q1.push(-2e9);
	q2.push(2e9);
	for (int i = 1; i <= n; i += 2) {
		ans1[i] = s2 - s1;
		if (a[i] <= q1.top()) {
			s1 += a[i];
			q1.push(a[i]);
		}
		else {
			s2 += a[i];
			q2.push(a[i]);
		}
		if (a[i + 1] <= q1.top()) {
			s1 += a[i + 1];
			q1.push(a[i + 1]);
		}
		else {
			s2 += a[i + 1];
			q2.push(a[i + 1]);
		}
		if (q1.size() > q2.size()) {
			s1 -= q1.top();
			s2 += q1.top();
			q2.push(q1.top());
			q1.pop();
		}
		if (q2.size() > q1.size()) {
			s2 -= q2.top();
			s1 += q2.top();
			q1.push(q2.top());
			q2.pop();
		}
	}
	while (!q1.empty()) q1.pop();
	while (!q2.empty()) q2.pop();
	q1.push(-2e9);
	q2.push(2e9);
	s1 = s2 = 0;
	for (int i = n; i >= 1; i -= 2) {
		ans2[i] = s2 - s1;
		if (a[i] <= q1.top()) {
			s1 += a[i];
			q1.push(a[i]);
		}
		else {
			s2 += a[i];
			q2.push(a[i]);
		}
		if (a[i - 1] <= q1.top()) {
			s1 += a[i - 1];
			q1.push(a[i - 1]);
		}
		else {
			s2 += a[i - 1];
			q2.push(a[i - 1]);
		}
		if (q1.size() > q2.size()) {
			s1 -= q1.top();
			s2 += q1.top();
			q2.push(q1.top());
			q1.pop();
		}
		if (q2.size() > q1.size()) {
			s2 -= q2.top();
			s1 += q2.top();
			q1.push(q2.top());
			q2.pop();
		}
	}
	for (int i = 1; i <= n; i += 2) {
		ans = max(ans, ans1[i] + ans2[i]);
	}
	cout << ans << endl;
	return 0;
}
```

---

### 题解 2：AT_arc196_a [ARC196A] Adjacent Delete

- 作者：suzune_max（UID 1765333）
- 发布时间：2026-11-14 21:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/it1fp769

原题链接：[AT_arc196_a [ARC196A] Adjacent Delete](https://www.luogu.com.cn/problem/AT_arc196_a)。

### 题意简介

给定一个长度为 $N$ 的数列，一个操作为删除数列中**相邻**的元素，获得的贡献为**差的绝对值**。

要求不断对数列进行该操作**直到**数列长度 $\le 1$，求可能的最大贡献和。

$2 \le N \le 3 \times 10^5。$

对于数列的每个元素 $A_i$，满足 $1 \le A_i \le 10^9$。

### 解题思路

看到题目描述，贡献为差的绝对值，我感觉像个**贪心**，所以不妨先考虑**最朴素的贪心**，目的就是让差的绝对值更大，也就是**尽量用更大的减去更小的**。

注意到每次操作会删除两个元素，所以最多进行 $\lfloor \frac{N}{2} \rfloor$ 次操作。**换句话说，我们需要找到 $\lfloor \frac{N}{2} \rfloor$ 个“大的数”减去 $\lfloor \frac{N}{2} \rfloor$ 个“小的数”。**

至此，我们将原问题转化为了一个**染色**问题。具体地，**对于一个偶数长度连续段，一个数要么是大的数，要么是小的数。那么总贡献自然是大的数的和减去小的数的和**。形式化地说，令大数之和为 $sum_{max}$，小数之和为 $sum_{min}$，则答案 $ans$ 满足：

$$
ans = sum_{max} - sum_{min}
$$

但是，注意到原题存在“**相邻元素才能操作**”的约束，我在此简短证明为什么该约束不必考虑。

令命题 $p$：对于一个偶数长度连续段，必定存在某两个元素，一个属于大数，一个属于小数。

假设 $p$ 不成立，即任意的两个元素，均属于大数或均属于小数，则**显然归纳可证整个序列都均属于大数或均属于小数，与序列中存在大数和小数两个集合矛盾**，故  $p$ 得证。

综上所述，偶数长度连续段问题解决。对于奇数长度连续段来说，由于一定存在一个元素会作为所有操作后的最终剩下的那个元素，也就是一个不参与任何操作的元素。那么**这个元素会天然将原序列切割为其左和其右两个偶数长度连续段**，只需要分别算出左侧和右侧的贡献，累加即可。

:::success[AC Code]

```cpp
#include<bits/stdc++.h>
#define ll long long

using namespace std;

const int N = 3e5+10;

int n;
int a[N];
int b[N];
ll ans1[N], ans2[N];

void Input(){
	cin >> n;
    for(int i=1;i<=n;i++){
        cin >> a[i];
        b[i] = a[i];
    }
}

priority_queue<int> lo;
priority_queue<int, vector<int>, greater<int> > hi;     
ll sum_lo = 0,sum_hi = 0;
void add(int x){
    if(lo.empty() || x <= lo.top()){
        lo.push(x);
        sum_lo += x;
    }else{
        hi.push(x);
        sum_hi += x;
    }
    while(lo.size() > hi.size() + 1){
        int tmp = lo.top();
        lo.pop();
        sum_lo-=tmp;
        hi.push(tmp);
        sum_hi+=tmp;
    }
    while(lo.size() < hi.size()){
        int tmp = hi.top();
        hi.pop();
        sum_hi-=tmp;
        lo.push(tmp);
        sum_lo+=tmp;
    }
}

void Solve(){
	if((n&1) == 0){
        sort(b+1,b+n+1);
        int mid = (1+n)>>1;
        ll sum1 = 0, sum2 = 0;
        for(int i=1;i<=mid;i++){
            sum1 += b[i];
        }
        for(int i=mid+1;i<=n;i++){
            sum2 += b[i];
        }
        cout << sum2 - sum1;
    }else{
        for(int i=1;i<=n;i++){
            add(a[i]);
            if((i&1) == 0) ans1[i] = sum_hi - sum_lo;
        }
        while(!lo.empty()) lo.pop();
        while(!hi.empty()) hi.pop();
        sum_hi = sum_lo = 0;
        for(int i=n;i>=1;i--){
            add(a[i]);
            if((i&1) == 0) ans2[i] = sum_hi - sum_lo;
        }
        ll ans=0;
        for(int i=1;i<=n;i+=2){
            ans = max(ans, ans1[i-1] + ans2[i+1]);
        }
        cout << ans;
    }
}

signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	
	int T=1;
	//cin >> T;
	while(T--){
		Input();
		Solve();
	}
	
	return 0;
}
```
:::

---

### 题解 3：题解：AT_arc196_a [ARC196A] Adjacent Delete

- 作者：niu_zh（UID 731149）
- 发布时间：2025-04-17 23:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ak7sbosq

#### 思路

考虑对 $n$ 的奇偶分类讨论。

对于 $n$ 是偶的情况。直接将后一半减去前一半即可，因为前后两半数量相等，所以一定可以一直删去后一半的一个值和前一半的一个值。

对于 $n$ 是奇的情况。由于只可能是剩一个下标是奇数的数。考虑使用对顶堆维护偶数前缀和后缀的后一半减前一半即可。

#### 代码


```cpp
/*
 * @FilePath: test.cpp
 * @Author: niu-zh
 */
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=3e5+5;
int a[N],ansf[N],ansb[N];
priority_queue<int,vector<int>,less<int>> pq1;
priority_queue<int,vector<int>,greater<int>> pq2;
signed main()
{
	int n;
	cin>>n;
	for (int i=1; i<=n; i++)
	{
		cin>>a[i];
	}
	if (n%2==0)
	{
		sort(a+1,a+n+1);
		int ans=0;
		for (int i=1; i<=n/2; i++)
		{
			ans+=a[i+n/2]-a[i];
		}
		cout<<ans;
	}
	else
	{
		int cnt1=0,cnt2=0;
		for (int i=2; i<=n; i+=2)
		{
			if (pq1.empty()||pq1.top()<a[i])
			{
				cnt2+=a[i];
				pq2.push(a[i]);
			}
			else
			{
				cnt1+=a[i];
				pq1.push(a[i]);
			}
			if (pq1.empty()||pq1.top()<a[i-1])
			{
				cnt2+=a[i-1];
				pq2.push(a[i-1]);
			}
			else
			{
				cnt1+=a[i-1];
				pq1.push(a[i-1]);
			}
			if (pq1.size()>pq2.size())
			{
				cnt1-=pq1.top();
				cnt2+=pq1.top();
				pq2.push(pq1.top());
				pq1.pop();
			}
			if (pq1.size()<pq2.size())
			{
				cnt1+=pq2.top();
				cnt2-=pq2.top();
				pq1.push(pq2.top());
				pq2.pop();
			}
			ansf[i]=cnt2-cnt1;
		}
		while (!pq1.empty())
		{
			pq1.pop();
		}
		while (!pq2.empty())
		{
			pq2.pop();
		}
		cnt1=cnt2=0;
		for (int i=n-1; i>=1; i-=2)
		{
			if (pq1.empty()||pq1.top()<a[i])
			{
				cnt2+=a[i];
				pq2.push(a[i]);
			}
			else
			{
				cnt1+=a[i];
				pq1.push(a[i]);
			}
			if (pq1.empty()||pq1.top()<a[i+1])
			{
				cnt2+=a[i+1];
				pq2.push(a[i+1]);
			}
			else
			{
				cnt1+=a[i+1];
				pq1.push(a[i+1]);
			}
			if (pq1.size()>pq2.size())
			{
				cnt1-=pq1.top();
				cnt2+=pq1.top();
				pq2.push(pq1.top());
				pq1.pop();
			}
			if (pq1.size()<pq2.size())
			{
				cnt1+=pq2.top();
				cnt2-=pq2.top();
				pq1.push(pq2.top());
				pq2.pop();
			}
			ansb[i]=cnt2-cnt1;
		}
		int ans=0;
		for (int i=1; i<=n; i+=2)
		{
			ans=max(ans,ansf[i-1]+ansb[i+1]);
		}
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

### 题解 4：[ARC196A] Adjacent Delete 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2025-04-10 17:08
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/be3h3x41

假设 $n$ 是偶数。如果我们忽略删除相邻数的条件，即可以任选两个数相减，那么答案应该是前 $\frac{n}{2}$ 大的数（记作“较大数”）的和减去前 $\frac{n}{2}$ 小的数（记作“较小数”）的和。

容易发现，当我们只能选相邻的数相减时，依然可以达到这个答案，因为在任意时刻，总存在至少一对较大数与较小数相邻。

当 $n$ 是奇数，那么一定有一个元素不被选，且这个元素一定在奇数位，这样才能把数组分成长度为偶数的两段。枚举不被选的位置，用对顶堆维护前后两段的答案即可。

时间复杂度 $O(n \log n)$。

[提交记录](https://atcoder.jp/contests/arc196/submissions/64670397)

---

### 题解 5：ARC196A 题解

- 作者：Volsania（UID 1608908）
- 发布时间：2025-05-28 13:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bsy03yzm

# 题意

[题目传送门](https://www.luogu.com.cn/problem/AT_arc196_a)

**题目大意：**

给定长度为 $n$ 的序列 $a$，一次操作为删除一对邻项并贡献其差的绝对值，操作若干次直到序列长度小于 $2$，求最大贡献。

# 思路

首先 $n\le 3\times 10^5$，一般的区间 dp 不可做。

考虑拆贡献，每次的贡献都是相邻两项中“大数”减“小数”，我们希望整体来看永远有这个规律。

把其中一些数当作“大数”，剩下的当作“小数”。当操作可以选中所有数，即 $n$ 为偶数时，每次优的操作一定是选相邻的“大数”和“小数”作为一对。由于始终存在这样的数对，而“大数”始终正贡献，“小数”反之，则总贡献即为“大数”和减“小数”和。

当 $n$ 为奇数时，最终序列会剩下一个不可操作的数。它始终不参与操作，即可等同于它左边和右边的所有数都被操作掉，也就是说它左边和右边的所有数都有偶数个，它就一定在奇数位上。这回到了上面的问题，总贡献即为左右两边贡献之和，可以直接枚举取最大。

那么解决了总的问题，“大数”和“小数”具体是什么？不难想到由于每次贡献是“大数”减“小数”，因此根据定义，这样操作得到的贡献必须优于两个“大数”相减或两个“小数”相减，显然可知它们数量得相等。而且只能用“大数”减“小数”也说明所有“大数”都大于“小数”。根据这两条性质就可知“大数”即为序列前 $\lfloor\frac n2\rfloor$ 大的数，“小数”反之亦然。

---

### 题解 6：题解：AT_arc196_a 删除邻项

- 作者：#SUSPENDED#（UID 1393230）
- 发布时间：2025-05-10 14:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4b5durmf

先看看数据，可哀的 $2 \le N \le 3 \times 10^5$，区间动规卡飞。

~~只能想其他方法了（废话）~~

手玩样例一，再多造几个 $N$ 为偶数的样例，就会发现，我们把大的一半的那些数标记加号，小的一半标记减号，则永远有一个加号和一个减号挨一起（手玩样例一就可以发现），而要保证得分最大就是要保证大的数与小的数同时删除。

这是可能就有人要问了，但没法保证最大的数与最小的数在一起啊？

仔细想想，就能明白，比如 $1, 5, 2, 3$，先删 $1, 5$ 与先删 $2, 3$ 是没有区别的。

偶数便想完了，再考虑奇数的情况。

无论怎么删，总要留一个数，$2 \le N \le 3 \times 10^5$，足够我们枚举最后剩下的数，剩下的就只能 $O(1)$ 或 $O(\log N)$ 了。

确定了剩下的数，剩下的就又是偶数的情况，但我们需要快速地知道大的一部分与小的一部分，这个不用多想，肯定对顶堆。

这就解决了。

代码：

```cpp
# include <bits/stdc++.h>
using namespace std;
long long n ,  sum , sumx , sumy , maxn , a[300010] , l[300010] , r[300010];
priority_queue <long long> x;
priority_queue <long long , vector <long long> , greater <long long> > y;
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	for(int i = 1 ; i <= n ; i ++)
	{
		cin >> a[i];
	}
	if(n == 3)
	{
		cout << min(abs(a[1] - a[2]) , abs(a[2] - a[3]));
		return 0;
	}
	if(!(n % 2))
	{
		sort(a + 1 , a + n + 1);
		for(int i = 1 ; i <= n / 2 ; i ++)
		{
			sum += a[i + n / 2] - a[i];
		}
		cout << sum;
		return 0;
	}
    y.push(2e9);
    x.push(-2e9);
	for(int i = 2 ; i <= n ; i += 2)
	{
		if(x.empty())
		{
			x.push(a[i - 1]);
			sumx += a[i - 1];
		}
		else if(a[i] > x.top())
		{
			y.push(a[i - 1]);
			sumy += a[i - 1];
		}
		else
		{
			x.push(a[i - 1]);
			sumx += a[i - 1];
		}
		if(x.empty())
		{
			x.push(a[i]);
			sumx += a[i];
		}
		else if(a[i] > x.top())
		{
			y.push(a[i]);
			sumy += a[i];
		}
		else
		{
			x.push(a[i]);
			sumx += a[i];
		}
		if(x.size() > y.size())
		{
			y.push(x.top());
			sumy += x.top();
			sumx -= x.top();
			x.pop();
		}
		else
		{
			x.push(y.top());
			sumx += y.top();
			sumy -= y.top();
			y.pop();
		}
		l[i] = sumy - sumx;
	}
	priority_queue <long long> newx;
	priority_queue <long long , vector <long long> , greater <long long> > newy;
	sumx = sumy = 0;
	x = newx , y = newy;
    y.push(2e9);
    x.push(-2e9);
	for(int i = n - 1 ; i >= 1 ; i -= 2)
	{
		if(x.empty())
		{
			x.push(a[i]);
			sumx += a[i];
		}
		else if(a[i] > x.top())
		{
			y.push(a[i]);
			sumy += a[i];
		}
		else
		{
			x.push(a[i]);
			sumx += a[i];
		}
		if(x.empty())
		{
			x.push(a[i + 1]);
			sumx += a[i + 1];
		}
		else if(a[i] > x.top())
		{
			y.push(a[i + 1]);
			sumy += a[i + 1];
		}
		else
		{
			x.push(a[i + 1]);
			sumx += a[i + 1];
		}
		if(x.size() > y.size())
		{
			y.push(x.top());
			sumy += x.top();
			sumx -= x.top();
			x.pop();
		}
		else
		{
			x.push(y.top());
			sumx += y.top();
			sumy -= y.top();
			y.pop();
		}
		r[i] = sumy - sumx;
	}
	for(int i = 1 ; i <= n ; i += 2)
	{
		maxn = max(maxn , l[i - 1] + r[i + 1]);
	}
	cout << maxn;
	return 0;
}
```

---

### 题解 7：题解：AT_arc196_a [ARC196A] Adjacent Delete

- 作者：_xguagua_Firefly_（UID 905636）
- 发布时间：2025-04-13 20:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3j1cr7oh

### 分析

考虑 $n$ 为偶数的情况。我们先不管必须相邻的条件，则答案一定是前 $\frac{n}{2}$ 大的数的和减去剩下的数的和，这个很显然。

再考虑把这个限制加回来，其实也是可行的。

证明一下，我们考虑将前 $\frac{n}{2}$ 小的标为 $0$，其它的标为 $1$。因为两种的数量相等，因此**一定**有相邻的 $0$ 和 $1$。消去相邻的，相当于 $n$ 减少了 $2$，依然满足，因此可以消完，满足。

因此，$n$ 为偶数的情况已经解决了，考虑 $n$ 为奇数的情况。我们枚举那个不能被删掉的数，需要满足左右两边的数的个数必须是偶数，所以只能剩下的那个数下标只能是奇数。左右两边就是上面 $n$ 为偶数的情况，所有位置的答案取 $\max$ 就是最终答案。

前 $\frac{n}{2}$ 小的值之和可以用线段树维护，时间复杂度 $\Omicron(n \log V)$，$V$ 表示值域。

---

### 题解 8：题解：AT_arc196_a [ARC196A] Adjacent Delete

- 作者：_O_v_O_（UID 782941）
- 发布时间：2025-04-12 15:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bupay3rw

$n\bmod 2=1$ 是这样的，$n\bmod 2=0$ 只用排序，然后，后面一半的和减去前面一半的和，可是 $n\bmod 2=1$ 考虑的就多了。

考虑证明 $n\bmod 2=0$ 的情况。

我们设将 $a$ 排序后排名为 $\frac n2$ 的数为 $x$，我们令 $> x$ 的数为 $\texttt{+}$，$\le x$ 的数为 $\texttt{-}$，那么很显然一定有一个 $\texttt{+}$ 与一个 $\texttt{-}$ 相邻，不停删掉即可。


---


那么 $n\bmod 2=1$ 时同理，很显然最后只可能留下来 $i\bmod 2=1$ 的 $i$，那么我们就考虑用对顶堆来维护每个偶数前缀的后一半和减去前一半和。再用相同的方法维护后缀，然后就行了。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N=3e5+5;
int n,a[N]; 
priority_queue<int,vector<int>,less<int>> qp1;
priority_queue<int,vector<int>,greater<int>> qp2;
int sum1,sum2;
int sum[N],summ[N];

signed main(){
	ios::sync_with_stdio(0),cin.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i];
	if(n%2==0){
		sort(a+1,a+n+1);
		int ans=0;
		for(int i=1;i<=n/2;i++){
			ans+=a[i+n/2]-a[i];
		}
		cout<<ans;
	}
	else{
		for(int i=2;i<=n;i+=2){
			if(qp1.empty()||qp1.top()<a[i]) qp2.push(a[i]),sum2+=a[i];
			else qp1.push(a[i]),sum1+=a[i];
			if(qp1.empty()||qp1.top()<a[i-1]) qp2.push(a[i-1]),sum2+=a[i-1];
			else qp1.push(a[i-1]),sum1+=a[i-1];
			if(qp1.size()>qp2.size()){
				sum1-=qp1.top();
				sum2+=qp1.top();
				qp2.push(qp1.top());
				qp1.pop();
			}
			if(qp1.size()<qp2.size()){
				sum1+=qp2.top();
				sum2-=qp2.top();
				qp1.push(qp2.top());
				qp2.pop();
			}
			sum[i]=sum2-sum1;
		}
		while(!qp1.empty()) qp1.pop();
		while(!qp2.empty()) qp2.pop();
		sum1=sum2=0;
		for(int i=n-1;i>=1;i-=2){
			if(qp1.empty()||qp1.top()<a[i]) qp2.push(a[i]),sum2+=a[i];
			else qp1.push(a[i]),sum1+=a[i];
			if(qp1.empty()||qp1.top()<a[i+1]) qp2.push(a[i+1]),sum2+=a[i+1];
			else qp1.push(a[i+1]),sum1+=a[i+1];
			if(qp1.size()>qp2.size()){
				sum1-=qp1.top();
				sum2+=qp1.top();
				qp2.push(qp1.top());
				qp1.pop();
			}
			if(qp1.size()<qp2.size()){
				sum1+=qp2.top();
				sum2-=qp2.top();
				qp1.push(qp2.top());
				qp2.pop();
			}
			summ[i]=sum2-sum1;
		}
		int ans=0;
		for(int i=1;i<=n;i+=2){
			ans=max(ans,sum[i-1]+summ[i+1]); 
		}
		cout<<ans<<endl;
	}
	return 0;
}

```

---

### 题解 9：题解：AT_arc196_a [ARC196A] Adjacent Delete

- 作者：Lucyna_Kushinada（UID 695194）
- 发布时间：2025-04-12 00:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/225tck07

# arc196_a Adjacent Delete

## 简要题意

给定一个长度为 $n$ 的数列 $a$，每次可以选择两个**相邻**的数字删除，产生的贡献为他们的差，一直删到不能删为止，最大化贡献之和。

$2\le n\le 3\times 10^5$，$1\le a_i\le 10^9$。

## 题解

一开始没看到相邻，写了一发贪心上去发现错了，然后看到了相邻，然后就没想过贪心了。

但正解就是贪心，而且有一个非常反直觉的结论：$n$ 为偶数的时候，相邻选和任意选对这题来说是等价的，至于为什么我交了一发错了，是因为 $n$ 为奇数的情况没处理好，误打误撞让我卡了很久。

先来理解那个结论为什么是对的：

考虑把前 $\frac{n}{2}$ 大的数标记为 `+`，前 $\frac{n}{2}$ 小标记为 `-`，那么删数的操作其实就是把相邻 `+` 和 `-` 相消，显然在序列非空的时候，一定会有相邻的 `+` 和 `-`，那么不管怎么样，最后的贡献都是前 $\frac{n}{2}$ 大之和减去前 $\frac{n}{2}$ 小之和。

那么当 $n$ 为偶数的时候，答案就是前 $\frac{n}{2}$ 大之和减去前 $\frac{n}{2}$ 小之和。

而当 $n$ 为奇数的时候，删到最后会剩下来一个数，那么答案就不能像上面那么计算了。

考虑枚举一个数为最后剩下的数，把它右左边分为两个偶数长度的序列，那么贡献就是左边的加上右边的贡献（计算方式如上），答案就是枚举过程中的最大贡献。

这个过程暴力做是过不了的，要用数据结构来实时维护一个集合中前 $\frac{n}{2}$ 大之和和前 $\frac{n}{2}$ 小之和，对顶堆，主席树等数据结构都能做，但是对顶堆太难调了，当场给我创死了，所以后面写了主席树，调都没调就过了。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define rep(i,l,r) for(int i=(l);i<=(r);++i)
#define per(i,l,r) for(int i=(r);i>=(l);--i)
#define pr pair<int,int>
#define fi first
#define se second
#define pb push_back
#define all(x) (x).begin(),(x).end()
#define sz(x) (x).size()

#define N 300010
#define ll long long

const int lim=1e9;
int n,a[N],rt[N];

struct HJT{
    #define mid ((l+r)>>1)

    int cnt=0;

    struct node{
        int ls,rs,cnt;
        ll sum;
    }tr[N*41];

    inline void ins(int pre,int &k,int l,int r,int d){
        k=++cnt;

        tr[k]=tr[pre];
        tr[k].cnt++;
        tr[k].sum+=d;

        if(l==r){
            return;
        }

        if(d<=mid){
            ins(tr[pre].ls,tr[k].ls,l,mid,d);
        }
        else{
            ins(tr[pre].rs,tr[k].rs,mid+1,r,d);
        }
    }

    inline ll ask_mn(int x,int y,int l,int r,int kth){
        if(l==r){
            return (long long)kth*l;
        }

        if(tr[tr[y].ls].cnt-tr[tr[x].ls].cnt<kth){
            return tr[tr[y].ls].sum-tr[tr[x].ls].sum+ask_mn(tr[x].rs,tr[y].rs,mid+1,r,kth-(tr[tr[y].ls].cnt-tr[tr[x].ls].cnt));
        }

        return ask_mn(tr[x].ls,tr[y].ls,l,mid,kth);
    }

    inline ll ask_mx(int x,int y,int l,int r,int kth){
        if(l==r){
            return (long long)kth*l;
        }

        if(tr[tr[y].rs].cnt-tr[tr[x].rs].cnt<kth){
            return tr[tr[y].rs].sum-tr[tr[x].rs].sum+ask_mx(tr[x].ls,tr[y].ls,l,mid,kth-(tr[tr[y].rs].cnt-tr[tr[x].rs].cnt));
        }

        return ask_mx(tr[x].rs,tr[y].rs,mid+1,r,kth);
    }

    #undef mid
}t;

signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);

    cin>>n;
    rep(i,1,n){
        cin>>a[i];
        t.ins(rt[i-1],rt[i],1,lim,a[i]);
    }

    if(n%2==0){
        ll ans=0;

        sort(a+1,a+1+n);
        rep(i,1,n/2){
            ans+=a[n-i+1]-a[i];
        }

        cout<<ans<<"\n";

        return 0;
    }

    ll ans=0;

    int i=1;
    while(i<=n){
        ll l=0,r=0;

        if(i!=1){
            l=t.ask_mx(rt[0],rt[i-1],1,lim,(i-1)/2)-t.ask_mn(rt[0],rt[i-1],1,lim,(i-1)/2);
        }
        if(i!=n){
            r=t.ask_mx(rt[i],rt[n],1,lim,(n-i)/2)-t.ask_mn(rt[i],rt[n],1,lim,(n-i)/2);
        }

        ans=max(ans,l+r);

        i+=2;
    }

    cout<<ans<<"\n";

    return 0;
}
```

---

### 题解 10：题解：AT_arc196_a [ARC196A] Adjacent Delete

- 作者：千花秋雨（UID 826079）
- 发布时间：2025-09-10 21:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zzqs3u39

$n$ 偶数，显然希望前一半大的数字（且称 $A$ 类数字）都做正贡献，后半（且称 $B$ 类）迫不得已做负贡献。

这个下界是肯定可以取到的，因为总要有一个 $B$ 类数字旁边有 $A$ 类和其抵消并产生贡献。

为什么？因为 $B$ 类旁边没有出现 $A$ 类的充要条件是整个序列全是 $B$ 类数字，显然不可能。$B$ 类只占一半。

奇数的话，发现最好是只留下一个单身狗不和其它数字抵消。

那么也就不会让下标偶数的做单身狗。不然其左边个数为奇数，必定又多一个单身狗，这是不优的。

挨个枚举单身狗是谁，然后左右分别处理。

---

难点在于维护。这里直接以代码形式展示。

:::info[WITH ANNOTATION]

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define For(i,l,r) for(int i=l;i<=r;i++)
const int N=3e5+10;
int n,a[N];
ll f[N],g[N],ans;
void solve(ll *f){
	ll res=0;
	priority_queue<int>q,q2;//对顶堆，不会去学 
	For(i,1,n){
    	if(!q2.empty()&&q2.top()>a[i]){//q2不空&q2的顶部元素大于当前元素a[i]
        	res+=2*q2.top();//将q2顶部元素的两倍加入结果（相当于先加后减，为后续调整做准备）
        	q.push(-q2.top());//将q2顶部元素取负后加入q（q是小根堆，存储较小的一半元素）
        	q2.pop();//移除q2的顶部元素
        	q2.push(a[i]);//将当前元素a[i]加入q2（q2是大根堆，存储较大的一半元素）
        	res-=a[i];//从结果中减去当前元素a[i]
    	}
    	else{
        	q.push(-a[i]);//如果不满足上述条件，直接将当前元素取负后加入q
        	res+=a[i];//将当前元素加入结果
    	}
    	while(q.size()>q2.size()+1){//保持q的大小最多比q2大1（维持两个堆的平衡）
        	//调整两个堆的元素分布，保持平衡
        	res+=2*q.top();//q的顶部是负值，加两倍相当于减去该值的两倍
        	q2.push(-q.top());//将q的顶部元素（取负后）加入q2
        	q.pop();//移除q的顶部元素
    	}
    	f[i]=res;//存储前i个元素的最大得分贡献
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	For(i,1,n)cin>>a[i];
	solve(f);reverse(a+1,a+n+1);//把后一半翻到前面方便g处理 
	solve(g);reverse(g+1,g+n+1);//翻转以符合下面查询后一半的顺序(g[i+1])
	/*简单说，f是处理前缀贡献，g是后缀贡献*/ 
	if(n&1){For(i,0,n){i++;/*跳过偶数情况*/ans=max(ans,f[i-1]+g[i+1]);/*i左右侧分别的最大贡献*/}}
	else ans=f[n];
	cout<<ans;
	return 0;
}

```
:::

:::info[NO ANNOTATION]
```cpp
#include<bits/stdc++.h> 
using namespace std;
#define ll long long
#define For(i,l,r) for(int i=l;i<=r;i++)
const int N=3e5+10;
int n,a[N];
ll f[N],g[N],ans;
void solve(ll *f){
	ll res=0;priority_queue<int>q,q2; 
	For(i,1,n){
		if(!q2.empty()&&q2.top()>a[i]){
			res+=2*q2.top();q.push(-q2.top());
			q2.pop();q2.push(a[i]);res-=a[i];
		}
		else{q.push(-a[i]);res+=a[i];}
		while(q.size()>q2.size()+1){res+=2*q.top();q2.push(-q.top());q.pop();}
		f[i]=res;
	}
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;For(i,1,n)cin>>a[i];
	solve(f);reverse(a+1,a+n+1); 
	solve(g);reverse(g+1,g+n+1); 
	if(n&1){For(i,0,n){i++;ans=max(ans,f[i-1]+g[i+1]);}}
	else ans=f[n];
	cout<<ans;
	return 0;
}

```
:::

---

### 题解 11：题解：AT_arc196_a [ARC196A] Adjacent Delete

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-04-13 20:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e3qag82r

看榜发现【】好久都没过这题，所以来看一下。

首先绝对值可以拆了，变成对答案产生一正一负的贡献。同时肯定会操作到只剩不到两个。

考虑 $n$ 是偶数怎么做，实际上就是前一半减后一半，因为总能找到相邻且贡献符号不同的两个位置。

考虑 $n$ 是奇数，考虑枚举那个留到最后的位置，预处理每个前后缀的前一半减后一半的值即可。

```cpp
#include<bits/stdc++.h>
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define per(i,r,l) for(int i=(r);i>=(l);i--)
#define repll(i,l,r) for(ll i=(l);i<=(r);i++)
#define perll(i,r,l) for(ll i=(r);i>=(l);i--)
#define pb push_back
#define ins insert
#define clr clear
using namespace std;
namespace ax_by_c{
typedef long long ll;
const int N=3e5+5;
int n;
ll a[N],pre[N],suf[N];
ll _lst(multiset<ll> &S){
	auto it=S.end();
	it--;
	return *it;
}
void slv(){
	scanf("%d",&n);
	rep(i,1,n)scanf("%lld",&a[i]);
	if(n%2==0){
		ll ans=0;
		sort(a+1,a+1+n);
		rep(i,1,n){
			if(i<=n/2)ans-=a[i];
			else ans+=a[i];
		}
		printf("%lld\n",ans);
		return ;
	}
	{
		ll sum=0;
		multiset<ll>s1,s2;
		rep(i,1,n){
			sum-=a[i];
			s1.ins(a[i]);
			while(s1.size()*2>i){
				auto it=s1.end();
				it--;
				sum+=(*it)*2;
				s2.ins(*it);
				s1.erase(it);
			}
			while(s2.size()*2>i){
				auto it=s2.begin();
				sum-=(*it)*2;
				s1.ins(*it);
				s2.erase(it);
			}
			while(s1.size()&&s2.size()&&_lst(s1)>(*s2.begin())){
				auto xx=s1.end(),yy=s2.begin();
				xx--;
				ll w1=*xx,w2=*yy;
				s1.erase(xx),s2.erase(yy);
				s1.ins(w1),s2.ins(w2);
				sum+=(w1-w2)*2;
			}
			pre[i]=sum;
		}
	}
	{
		ll sum=0;
		multiset<ll>s1,s2;
		per(i,n,1){
			sum-=a[i];
			s1.ins(a[i]);
			while(s1.size()*2>(n-i+1)){
				auto it=s1.end();
				it--;
				sum+=(*it)*2;
				s2.ins(*it);
				s1.erase(it);
			}
			while(s2.size()*2>(n-i+1)){
				auto it=s2.begin();
				sum-=(*it)*2;
				s1.ins(*it);
				s2.erase(it);
			}
			while(s1.size()&&s2.size()&&_lst(s1)>(*s2.begin())){
				auto xx=s1.end(),yy=s2.begin();
				xx--;
				ll w1=*xx,w2=*yy;
				s1.erase(xx),s2.erase(yy);
				s1.ins(w1),s2.ins(w2);
				sum+=(w1-w2)*2;
			}
			suf[i]=sum;
		}
	}
	ll ans=0;
	rep(i,1,n)if(i%2==1)ans=max(ans,pre[i-1]+suf[i+1]);
	printf("%lld\n",ans);
}
void main(){
	int T=1;
//	scanf("%d",&T);
	while(T--)slv();
}
}
int main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ax_by_c::main();
	return 0;
}
```

---

### 题解 12：题解：AT_arc196_a [ARC196A] Adjacent Delete

- 作者：Hoshino_Echo（UID 547238）
- 发布时间：2025-09-10 22:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gw6p7ybn

分讨题。

考虑对于 $n$ 奇偶讨论。

如果 $n$ 是偶数的话直接用较大的 $\frac{n}{2}$ 个数去减较小的 $\frac{n}{2}$ 个数，很容易证明一定成立。

然后是奇数的话留下的数下标定为奇数。

考虑把数组一边移动一边拍到权值线段树上记录一些东西，再做一个前缀和。

每次直接查询前 $\frac{i}{2}$ 大的数的和，从后往前同理。

大抵就是，把左右两边当作 $n$ 为偶数处理，但必须借助一些 ds。

---

