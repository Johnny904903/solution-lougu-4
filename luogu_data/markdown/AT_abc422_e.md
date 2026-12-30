# AT_abc422_e [ABC422E] Colinear

- 难度：提高+/省选−（difficulty=4）
- 标签：分治, 随机化
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc422_e

## 题目描述

在一个二维平面上有 $N$ 个点，其中 $N$ 是奇数。第 $i$ 个点的坐标是 $(x_i, y_i)$。所有点的坐标都互不相同。  
请判断是否存在一条直线经过多于一半的 $N$ 个点，如果存在，请输出该直线。  
对于满足约束条件的任意输入，如果存在满足条件的直线，则存在一组整数组 $a, b, c$ 使得直线方程可表示为 $ax+by+c=0$，且 $-10^{18} \leq a, b, c \leq 10^{18}$，并且 $(a, b, c) \neq (0, 0, 0)$。请输出这组 $a, b, c$。

## 输入格式

输入从标准输入读入，格式如下：

> $N$  
> $x_1$ $y_1$  
> $x_2$ $y_2$  
> $\vdots$  
> $x_N$ $y_N$

## 输出格式

如果不存在满足条件的直线，输出 `No`。  
如果存在满足条件的直线，输出两行。第一行输出 `Yes`，第二行按照顺序输出 $a, b, c$，用空格分隔。要求 $-10^{18} \leq a, b, c \leq 10^{18}$ 且 $(a, b, c) \neq (0, 0, 0)$。  
如果有多个满足条件的答案，输出任意一个都可以。

## 样例

### 样例输入 #1

```text
3
1 1
3 2
2 4
```

### 样例输出 #1

```text
Yes
2 1 -8
```

### 样例输入 #2

```text
5
5 2
1 3
2 6
4 4
5 4
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
11
-9374372 85232388
-60705467 86198234
-7475320 80628487
98066347 -23868213
-12177678 85284287
30535572 -35358356
51324557 22410787
28854279 44658587
-28804873 82911971
65052073 8819187
-67744430 68365758
```

### 样例输出 #3

```text
Yes
4655800 4702358 -344340416016346
```

## 提示

### 样例解释1

直线 $2x+y-8=0$ 经过了第 2 个和第 3 个点，所以满足条件。

### 样例解释2

不存在满足条件的直线。

### 约束条件

- $3 \leq N \leq 5 \times 10^5$
- $N$ 是奇数。
- $-10^8 \leq x_i \leq 10^8$
- $-10^8 \leq y_i \leq 10^8$
- 如果 $i \neq j$，则 $(x_i, y_i) \neq (x_j, y_j)$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc422_e Colinear

- 作者：Shimarin1001（UID 1417178）
- 发布时间：2025-09-12 21:53
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/e64pi91j

提供一种不需要随机化的做法。

如果存在满足条件的直线，那么直线上的点在原数组中肯定不会距离太远。具体来讲，一定可以在这条直线上找到两个点，使这两个点在原数组中的下标差不超过 $2$。

求两个点确定的直线解析式是 $O(1)$ 的，而检查一条直线是否满足条件是 $O(n)$ 的，我们只找每个点向后的两个点，求出它们确定的直线的解析式，并用一个桶记录每个解析式的出现次数。

最终满足条件的直线一定是出现次数较多的直线，理论上只需要检查出现次数最多和次多的直线即可。

---

### 题解 2：题解：AT_abc422_e Colinear

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-01-02 12:41
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/9luvtb9n

[原题传送门](https://atcoder.jp/contests/abc422/tasks/abc422_e)。

这里给出一种确定性做法，并严格证明其复杂度和正确性。

首先，我们定义广义答案直线为穿过至少 $\lceil n / 2 \rceil$ 个点的直线。

很明显，如果 $n$ 是奇数，则任意一条广义答案直线一定是可行的方案。

然后，定义 $\operatorname{f}(l,r)$ 为序列 $a_l, \cdots ,a_n$ 的所有广义答案直线的集合。

定义搞完了，现在我们来求解一下 $\operatorname{f}(1,n)$。

~~以上均为废话。~~

我们采用分治的策略求解 $\operatorname{f}(1,n)$。

一个有利条件：如果一条直线是序列 $a_1, \cdots, a_n (n \geq 6)$ 的广义答案直线，则它要么是 $a_1, \cdots, a_{\lfloor n / 2 \rfloor}$ 的一条广义答案直线，要么是 $a_{\lfloor n / 2 \rfloor + 1}, \cdots, a_n$ 的一条广义答案直线。

这个有利条件给分治求解提供了有利条件。

如果我们要求解 $\operatorname{f}(l,r)$：

- 如果 $r - l + 1 \leq 6$，暴力枚举答案。

- 否则，先求出候选答案集合 $ans_1=\operatorname{f}(l,(l+r)/2)$ 和 $ans_2=\operatorname{f}((l+r)/2+1,r)$，然后暴力判断所有属于 $ans_1$ 或者属于 $ans_2$ 的直线是否属于 $\operatorname{f}(l,r)$。

有人要喊了：你这做法不是 $\mathcal{O}(n^2)$ 的吗？

还真不是，它是 $\mathcal{O}(n \log n)$ 的。

现在我们来证明它是 $\mathcal{O}(n \log n)$ 的：

1. 很明显，两条**不同的**直线最多有 $1$ 个交点。

2. 如果 $n \geq 5$，则它最多有三条不同的广义答案直线。因为如果它存在至少 $4$ 条**不同的**广义答案直线，则至少 $(n/2) \times 4 - 4$ 个点被它们经过（每条直线穿过的最少点数减去交点的最大数量），那么需要 $(n/2) \times 4 - 4 \leq n$，解得 $n \leq 4$。

3. 很明显，$n=3$ 时只有 $3$ 条，$n=4$ 时最多只有 $6$ 条。

4. 由第二条可知，我们每次求某个 $\operatorname{f}(l,r)$ 时所需要检查的直线总量为 $\mathcal{O}(1)$，而检查一条直线是均摊 $\mathcal{O}(\log n)$ 的，所以总的复杂度为 $\mathcal{O}(n \log n)$。

对于如何判断两条直线是否等价，我的方法是：对于一条直线 $ax+by+c=0$，我们强制把它变成 $a$ 为非负整数，且 $\gcd(a,\gcd(b,c))=1$ 的直线，特别的，在这里，$\gcd(0,x)=1$ 和 $\gcd(x,0)=1$ 对于任意整数 $x$ 成立。有了这个限制之后，每条直线都有且仅有一种解析式。

时间复杂度：$\mathcal{O}(n \log V)$，其中 $V$ 是值域（性能瓶颈在求 $\gcd$），空间复杂度：$\mathcal{O}(n)$，而且绝大多数情况下根本就跑不满，所以跑得飞快。

实际上可以做到 $\mathcal{O}(n \log n)$，但是没必要，故不赘述。

代码（$140$ 毫秒）：

```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;

int main (){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);

	int n;
	cin >> n;

	vector<int> x(n + 1),y(n + 1);

	for (int i = 1;i <= n;i++)
		cin >> x[i] >> y[i];

	auto get_line = [&](int x1,int y1,int x2,int y2) -> array<i64,3> {
		if (x1 == x2)
			return {-1LL,0LL,x1 * 1LL};

		//ax1+y1+c=0
		//ax2+y2+c=0
		//a(x1-x2)=y2-y1
		//a=(y2-y1)/(x1-x2)
		//(y2-y1)/(x1-x2)*x1+y1+c=0
		//c=(y1-y2)/(x1-x2)*x1-y1
		//(y2-y1)/(x1-x2),1,(y1-y2)/(x1-x2)*x1-y1
		//y2-y1,x1-x2,(y1-y2)*x1-y1*(x1-x2)

		return {y2 - y1,x1 - x2,(y1 - y2) * 1LL * x1 - y1 * 1LL * (x1 - x2)};
	};

	auto jz = [&](array<i64,3> x){
		if (x[0] < 0) x[0] = -x[0],x[1] = -x[1],x[2] = -x[2];

		i64 gcd = __gcd(x[0],__gcd(abs(x[1]),abs(x[2])));

		x[0] /= gcd,x[1] /= gcd,x[2] /= gcd;
		return x;
	};

	auto solve = [&](auto &&self,int l,int r){
		vector<array<i64,3>> ret;

		auto chk = [&](array<i64,3> ln){
			for (auto i:ret) if (i == ln) return ;

			int cnt = 0;

			for (int i = l;i <= r;i++)
				cnt += !(x[i] * ln[0] + ln[1] * y[i] + ln[2]);

			if (cnt << 1 >= r - l + 1)
				ret.push_back(ln);
		};

		if (r - l + 1 <= 6){
			for (int i = l;i < r;i++)
				for (int j = i + 1;j <= r;j++)
					chk(jz(get_line(x[i],y[i],x[j],y[j])));

			return ret;
		}

		int mid = l + r >> 1;

		for (auto i:self(self,l,mid))
			chk(i);

		for (auto i:self(self,mid + 1,r))
			chk(i);

		return ret;
	};

	auto v = solve(solve,1,n);

	if (v.empty()){
		cout << "No\n";
		return 0;
	}

	cout << "Yes\n" << v[0][0] << ' ' << v[0][1] << ' ' << v[0][2] << '\n';
}
```

注：此做法并非原创，原创文章见[这里](https://atcoder.jp/contests/abc422/editorial/13859)（实在只能找到日语文章，见谅），包含更严谨的证明。

都看到这了还不点个赞，

~~那还是个人类吗？~~

---

### 题解 3：题解：AT_abc422_e Colinear

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-09-08 12:30
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/blz1tzgb

直接做是很难的。注意到它只叫我们求一条穿过至少一半的点的线，那么假设有这样的线，我们随机选择一个点，它会在这条线上的概率至少是 $\frac 1 2$。

于是随机枚举两个点并将这两个点对应的直线连起来，暴力算一下有多少个点在上面，那么选中的概率至少是 $\frac 1 4$ 的，前提是有这样的线。

然后就做完了，随机选出 $20$ 条线，算出它的表达式，并确认这条线是否穿过一半的点即可。

至于算表达式，解方程即可，您都知道一次函数了，不至于不会解二元一次方程组吧。

记得验证时开 __int128，并注意这条线与 $y$ 轴平行的情况。

[Submission](https://atcoder.jp/contests/abc422/submissions/69159125)。

---

### 题解 4：题解：AT_abc422_e [ABC422E] Colinear

- 作者：HYJ37567（UID 665533）
- 发布时间：2025-12-19 11:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rf8u150o

首先考虑暴力。

因为两点确定一条直线，故我们可以枚举两个点，再 $O(n)$ 求一遍有多少个点经过这条直线。

但是这样肯定会超时，所以我们考虑乱搞。

首先假定存在一条直线穿过一半以上的点，不妨设为 $m$ 个点，那么随机选择两个点都在这条直线上的概率为 ${C_{m}^{2} \over C_{n}^{2}} \approx {m^2 \over n^2}$，由于 $m \ge {n \over 2}$，故这个概率至少为 $1 \over 4$，我们只需要选择随机的 $100$ 对点，那失败的概率就可以估计为 $0$，每次验证的时间复杂度都是 $O(n)$ 的，可以通过此题。

代码
```
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=5e5+5;
ll n;
struct st
{
	ll x,y;
}a[N];
int main()
{
	srand(time(0));
	scanf("%lld",&n);
	for(int i=1;i<=n;i++)
	{
		scanf("%lld%lld",&a[i].x,&a[i].y);
	}
	for(int sum=1;sum<=100;sum++)
	{
		ll x=rand()%n+1,y=rand()%n+1;
		while(x==y) y=rand()%n+1;
		ll resa=a[x].y-a[y].y,resb=a[y].x-a[x].x,resc=a[x].x*a[y].y-a[y].x*a[x].y;
		ll ans=0;
		for(int i=1;i<=n;i++)
		{
			if(resa*a[i].x+resb*a[i].y+resc==0) ans++;
		}
		if(ans>n/2)
		{
			printf("Yes\n %lld %lld %lld\n",resa,resb,resc);
			return 0;
		}
	}
	printf("No\n");
	return 0;
}
```

---

### 题解 5：随机化？

- 作者：YU_QE（UID 1266309）
- 发布时间：2025-12-15 13:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7p46svsp

我们发现，无论怎么优化都无法改变 $\mathcal{O}(n^3)$ 的时间复杂度，怎么办？或许可以乱搞，设 $k = 100$，随机选择两个点 $k$ 次，判断是否符合条件。发现居然过了。

- 什么原因？我们可以先算算一次随机选取正确的概率，因为两点确定一条直线，如果有一个合法的直线，就有 $\dfrac{n}{2}$ 个点可以选，任意选 $2$ 个，方案数为 $\dbinom{2}{\frac{n}{2}}$。所以，正确的概率就是 $\dfrac{\dbinom{2}{\frac{n}{2}}}{\dbinom{2}{n}} \approx \dfrac{3}{4}$，那么出错的概率就是 $1 - \dfrac{3}{4} = \dfrac{1}{4}$。$k$ 次出错就是 $( \dfrac{1}{4})^k$，$k = 100$ 时，出错的概率就是 $(\dfrac{1}{4})^{100} \approx 6 \times 10 ^ {-61}$，那么如果你 WA 了，请立刻下楼买彩票。
  
- $a, b, c$ 怎么算？假设有两个点：
  $$a \times x_1 + b \times y_1 + c = 0 \ (1)$$
  $$a \times x_2 + b \times y_2 + c = 0 \ (2)$$
  可以从两个方程中消去 $c$：
  $$(1) - (2) : a (x_1 - x_2) + b(y_1 - y_2) = 0$$
  即：
  $$a (x_1 - x_2) =  b(y_2 - y_1)$$\
  观察，发现一组解：
  $$a = y_2 - y_1, b = x_1 - x_2$$
  带入 $(1)$ 得：
  $$c=x_2 \times y_1−x_1 \times y_2$$
  所以，$a,b,c$ 就可以快速地求出来了。

```cpp
#include <bits/stdc++.h>
typedef long long ll;
constexpr int N = 5e5 + 10;
using namespace std;
int n;
ll x[N], y[N];
mt19937 rnd(time(0));
int main() {
	cin >> n;
	for (int i = 1; i <= n; ++i) cin >> x[i] >> y[i];
	for (int l = 1; l <= 100; ++l) {
		int p = (rnd() % n) + 1, q = (rnd() % n) + 1;
		if (p == q) continue;
		ll a = y[q] - y[p], b = x[p] - x[q];
		ll c = x[q] * y[p] - x[p] * y[q];
		int cnt = 0;
		for (int i = 1; i <= n; ++i) {
			if (a * x[i] + b * y[i] + c == 0) cnt += 1;
		}
		if (cnt > n / 2) {
			cout << "Yes\n";
			cout << a << ' ' << b << ' ' << c << '\n';
			return 0;
		}
	}
	cout << "No\n";
	return 0;
} 
```
> [Link](https://atcoder.jp/contests/abc422/submissions/71739397)

感谢你用心看完。

---

### 题解 6：题解：AT_abc422_e Colinear

- 作者：wanghuwang666（UID 1179108）
- 发布时间：2025-09-17 14:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/x4qyn4f5

[题目传送门](https://atcoder.jp/contests/abc422/tasks/abc422_e)

----
先考虑一个问题，过点 $i$ 和点 $j$ 的直线将其怎样表示为 $ax+by+c=0$，设 $x_k$ 和 $y_k$ 表示第 $k$ 个点的横纵坐标，根据两点式：

$$
(y_j - y_i)(x - x_i) = (x_j - x_i)(y - y_i)\\
(y_j-y_i)x+(x_i-x_j)y+x_iy_j-x_jy_i\\
a=y_j-y_i,b=x_i-x_j,c=x_iy_j-x_jy_i
$$

我们可以枚举两个点，检查剩下的点是否满足 $ax+by+c=0$，时间复杂度 $O(N^3)$。

为了缩小时间复杂度，我们可以随机选择两个点计算共线点的数量，为了尽可能找到所有直线，我们可以重复多次随机选择。

设重复次数为 $t$，时间复杂度为 $O(Nt)$。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long 

using namespace std;

ll x[500005];
ll y[500005];
int main(){
	srand(time(0));
	int n;
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%lld%lld",&x[i],&y[i]);
	}
	int t=3000;//重复3000次足够了 
	ll a,b,c;
	bool flag=0;
	while(t--){
		int p=rand()%(n-1)+1;//在[1,n-1]选择随机数 
		int q=rand()%(n-p)+p+1;//在[p+1,n]选择随机数 
		a=y[q]-y[p];
		b=x[p]-x[q];
		c=x[q]*y[p]-x[p]*y[q];
		int sum=0;
		for(int i=1;i<=n;i++){
			if(a*x[i]+b*y[i]+c==0)++sum;
		}
		if(sum>n/2){
			flag=1;
			break;
		}
	}
	if(flag)printf("Yes\n%lld %lld %lld",a,b,c);
	else printf("No");
	return 0;
}
```

---

### 题解 7：AT_abc422_e

- 作者：HasNoName（UID 847051）
- 发布时间：2025-09-17 14:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oj96sfqg

### 思路
看到 $\frac{n+1}{2}$，首先想到随机化。

考虑有一道叫 [ghd](https://www.luogu.com.cn/problem/CF364D) 的题就是这个方法。

可以考虑任意取两条点连成的线有 $\frac{\frac{n+1}{4}\times\frac{n-1}{4}}{\frac{n}{2}\times\frac{n-1}{2}}=\frac{n+1}{4n}$ 的概率是正确答案。

所以速记两个点多次，每个点 $O(N)$ 判断即可。

出错概率是非常低的。
### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=500005;
struct T
{
    ll x,y;
}p[N];
int n;
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++)cin>>p[i].x>>p[i].y;
    mt19937 rand(31415926);
    for(int i=1;i<=200;i++)
    {
        int x=rand()%n+1,y=rand()%n+1;
        if(x==y)continue;
        ll a,b,c;
        a=-p[x].y+p[y].y;b=p[x].x-p[y].x;//点斜式
        c=-(a*p[x].x+b*p[x].y);
        int cnt=0;
        for(int j=1;j<=n;j++)
            if(a*p[j].x+b*p[j].y+c==0)cnt++;//判断
        if(cnt>n/2)
        {
            cout<<"Yes\n";
            cout<<a<<' '<<b<<' '<<c<<'\n';
            return 0;
        }
    }
    cout<<"No\n";
    return 0;
}
```

---

### 题解 8：题解 AT_abc422_e Colinear

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2025-09-10 16:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5os74923

# 题解 AT_abc422_e Colinear

upd on 13/9/2025：“枚举不出符合条件的直线的概率”式中 $\frac{3}{4}$ 错打为 $\frac{1}{4}$，已修改。

如果你做过 ABC301G，那直觉会告诉你：这题不太可能用正常的方法完成。

然后发现这题要求经过的点数过半，遂考虑随机化，每次随机两个点，则这两个点都在符合要求的直线上的概率大于 $\frac{1}{4}$。于是计算器按一下，如果按 $10^8$ 跑，也就是枚举 $200$ 对点，则枚举不出符合条件的直线的概率只有 $(\frac{3}{4})^{200}\approx 1.0286\times10^{-25}$，相当于 $0$。其实你随便跑个几十次就已经是十万分之一以下了。然后对于每个点对求出直线解析式后暴力跑每个点即可。

这题数据挺强的，好评。你需要单独判断两点 $x$ 相同的情况，而如果你使用实数型存储斜率，那你还必须以 `==` 判断是否相等，而不能比较差的绝对值与 $eps$ 的关系（至少 $eps=10^{-12}$ 或者以上时会 WA 十个点）。

```cpp
ios::sync_with_stdio(0);
srand(time(0));
cin>>n;
for(int i=0;i<n;i++){
	cin>>x[i]>>y[i];
}
for(int i=0;i<80;i++){
	ll u=rand()%n,v=rand()%n;
	while(u==v){
		u=rand()%n;v=rand()%n;
	}
	ld k=((ld)(y[u]-y[v]))/(x[u]-x[v]);
	ll cnt=0;
	for(int i=0;i<n;i++){
		if(i==u||x[u]==x[v]&&x[u]==x[i]||x[u]!=x[v]&&k==((ld)(y[u]-y[i]))/(x[u]-x[i])){
			cnt++;
		}
	}
	if(cnt*2>n){
		cout<<"Yes\n";
		if(x[u]==x[v]){
			cout<<"1 0 "<<0-x[u];
		}
		else{
			cout<<y[v]-y[u]<<' '<<x[u]-x[v]<<' '<<y[u]*(x[v]-x[u])-x[u]*(y[v]-y[u]);
		}
		return 0;
	}
}
cout<<"No";
```

---

### 题解 9：题解：AT_abc422_e Colinear

- 作者：LJQ0808（UID 1284873）
- 发布时间：2025-09-09 15:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1aib9qwb

[]()

# 题解
核心思想：如果存在一条直线 $L$ 经过至少 $k \ge \left\lceil\dfrac{N}{2}\right\rceil$ 个点，那么随机选择两个点，这两个点都在 $L$ 上的概率至少为：

$P\ge \dfrac{\binom{k}{2}}{\binom{N}{2}}\approx\dfrac{k^2}{N^2}$
 
对于 $k \ge \dfrac{N}{2}$，这个概率至少为 $\dfrac{1}{4}$。

算法步骤：

多次随机选择两个不同的点。

计算通过这两点的直线方程。

统计有多少个点在这条直线上。

如果点数 $\ge k$，则找到解。

正确性证明：

定理：如果存在满足条件的直线，那么随机采样 $O(1)$ 次后找到的概率接近 $1$。

证明：

设成功概率 $p = Ω(1)$。

进行 $m$ 次独立试验，失败概率为 $(1-p)^m$。

取 $m = 100$，失败概率小于 $\dfrac{3}{4}^{100} \approx 3.2 × 10^{-13}$。

因此算法几乎总能找到解。

AC code:
```
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int N=5e5+5;
int n;
ll x[N],y[N];
signed main(){
	//HAPPY!
	ios_base::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	srand(time(0));
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>x[i]>>y[i];
	}
	for(int ra=1;ra<=100;ra++){
		int i=rand()%(n)+1,j=rand()%(n)+1;
		if(i==j){
			continue;
		}
		ll a=y[j]-y[i],b=x[i]-x[j],c=x[j]*y[i]-x[i]*y[j];
		int cnt=0;
		for(int k=1;k<=n;k++){
			cnt+=(a*x[k]+b*y[k]+c==0);
		}
		if(cnt>=(n+1)/2){
			ll g=__gcd(__gcd(abs(a),abs(b)),abs(c));
			if(g){
				a/=g,b/=g,c/=g;
			}
			if(a<0){
				a=-a,b=-b,c=-c;
			}
			else if(!a && b<0){
				b=-b,c=-c;
			}
			cout<<"Yes\n"<<a<<" "<<b<<" "<<c<<"\n";
			return 0;
		}
	}
	cout<<"No\n";
	return 0;
}
```

---

### 题解 10：AT_abc422_e

- 作者：lrb828281（UID 815094）
- 发布时间：2025-09-10 22:03
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9rym90c8

~~Atcoder 官方随机化乱搞题~~

## Description
给定奇数 $N$ 和 $N$ 个点，求一条经过至少 $\frac{N+1}{2}$ 个点的直线或者报告这样的直线不存在
## Solution
容易想到 $\frac{N+1}{2}$ 是特殊的，想一下直线大概率会过编号相邻的点，怕特殊情况 random_shuffle 一下就行了  
但是求一条直线过多少点都要 $O(N)$ ，显然会 T，重新思考

注意到如果有过至少 $\frac{N+1}{2}$ 个点的直线，那么任取两个点过它的概率是不小的，算得至少 $\frac{1}{4}$  
随机取 100 对点，每一对点看两点连成的直线是否过至少 $\frac{N+1}{2}$ 个点即可
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int n;
struct L{
	ll a,b,c;
};
L solve(ll x,ll y,ll xx,ll yy){
	L t;
	t.a=(y-yy);
	t.b=(xx-x);
	t.c=x*yy-xx*y;
	return t;
}
struct cord{
	ll x,y;
}k[500005];
int f(L t){
	int ans=0;
	for(int i=1;i<=n;i++)
		if(t.a*k[i].x+t.b*k[i].y+t.c==0)ans++;
	return ans;
}
int main(){
	srand(time(0));
	cin>>n;
	for(int i=1;i<=n;i++)cin>>k[i].x>>k[i].y;
	random_shuffle(k+1,k+n+1);
	for(int i=1;i<=100;i++){
		int l=rand()%n+1,r=rand()%n+1;
		if(l==r)continue;
		L t=solve(k[l].x,k[l].y,k[r].x,k[r].y);
		if(f(t)>n/2){
			cout<<"Yes\n";
			cout<<t.a<<" "<<t.b<<" "<<t.c;
			return 0;
		}
	}
	cout<<"No";
	return 0;
}
```

---

### 题解 11：题解：AT_abc422_e Colinear

- 作者：CommandSR（UID 844860）
- 发布时间：2025-09-08 21:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b1ipjum0

## 题意

[link](https://www.luogu.com.cn/problem/AT_abc422_e)

## 题解

注意到如果存在一组解那么随机取两个在答案直线上的概率非常大，考虑卡时随机化。

所以只需要一直随机两个点，求出直线方程，判断落在直线上的点是否过半，如果过半就输出。如果快超时了就输出`No`。

## Code

```cpp
#include <bits/stdc++.h>
#define db double
#define ll long long
#define int long long
#define pc putchar
#define gc getchar
#define x1 x_1
#define x2 x_2
#define y1 y_1
#define y2 y_2
#define sz(x) ((int)x.size())
#define F(i, a, b) for (int i = (a); i <= (b); ++i)
#define D(i, a, b) for (int i = (a); i >= (b); --i)
#define TM cerr<<fabs(&Med-&Mbe)/1048576.0<<"MB "<<1.0*clock()/CLOCKS_PER_SEC*1000<<"ms\n"
using namespace std;
const int N = 5e5 + 5, K = 10;
int n;
struct V {
	int x, y;
} p[N];
struct S {
	int a, b, c;
};
bool Check(S s) {
	int cnt = 0, a = s.a, b = s.b, c = s.c;
	F(i, 1, n) {
		if (a * p[i].x + b * p[i].y + c == 0) ++cnt;
	}
	return (cnt > (n-1)/2);
}
int gcd(int x, int y) {
	while (y) {
		int tmp = y;
		y = x % y, x = tmp;
	}
	return abs(x);
}
S seg(int i, int j) {
	int x1 = p[i].x, y1 = p[i].y, x2 = p[j].x, y2 = p[j].y;
	if (x1 == x2 && y1 == y2) {
		return (S){0, 1, -y1};
	}
	int a = y2 - y1;
	int b = x1 - x2;
	int c = x2 * y1 - x1 * y2;
	int g = gcd(gcd(a, b), c);
	a /= g, b /= g, c /= g;
	return (S){a, b, c};
}
signed main() {
	srand(time(0));
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	cin >> n;
	F(i, 1, n) cin >> p[i].x >> p[i].y;
	random_shuffle(p + 1, p + 1 + n);
	while (1.0 * clock() / CLOCKS_PER_SEC <= 1.98) {
		int i = rand()%n + 1;
		int j = rand()%n + 1;
		S p = seg(i, j);
		if (Check(p)) {
			cout << "Yes\n";
			cout << p.a << ' ' << p.b << ' ' << p.c << '\n';
			return 0;
		}
	}
	cout << "No\n";
	return 0;
}
```

---

### 题解 12：题解：AT_abc422_e Colinear

- 作者：Defy_HeavenS（UID 493937）
- 发布时间：2025-09-08 17:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b25wi4n2

## [E - Colinear](https://atcoder.jp/contests/abc422/tasks/abc422_e)
随机一个点对，求出这个点对所对应直线的表达式（$ax+by+c=0$），枚举每一个点，求出满足这个表达式的点的个数，如果大于 $n$ 的一半，就找到了。

具体的，随机两个点 $(x_1,y_1),(x_2,y_2)$，其连成的直线表达式 $ax+by+c=0$ 中 $a,b,c$ 的一组可行解为 $a=y_1-y_2,b=x_2-x_2,c=x_1y_2-x_2y_1$。

一共有 $\frac{n(n-1)}{2}$ 个点对，由于经过一半以上的点都在一条直线上，所以合法点对数为 $\frac{\frac{n}{2}(\frac{n}{2}-1)}{2}$，随机正确的期望次数大概为 $4$，我代码中随机了 $100$ 次。

```cpp
const LL N=5e5+5;
LL n;
PII nd[N];

LL random(LL r,LL l=1){
	if(r==1) return 1;
	return (LL)rand()*rand()%(r-l)+l;
}

signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	srand(time(0));
	cin>>n;
	for(LL i=1;i<=n;i++){
		cin>>nd[i].fi>>nd[i].se;
	}
	for(LL i=1;i<=100;i++){
		LL u=random(n),v=random(n);
		if(u==v) continue;
		LL cnt=0,a=(nd[u].se-nd[v].se),b=(nd[v].fi-nd[u].fi),c=nd[u].fi*nd[v].se-nd[v].fi*nd[u].se;
		for(LL i=1;i<=n;i++){
			if(a*nd[i].fi+b*nd[i].se+c==0){
				cnt++;
			}
		}
		if(cnt>=n/2+1){
			yes<<a<<" "<<b<<" "<<c;
			return 0;
		}
	}
	no;
	return 0;
}
```

---

